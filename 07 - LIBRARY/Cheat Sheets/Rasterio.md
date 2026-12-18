# Rasterio Cheat Sheet — Data Analyst, Hydrology & GIS Reference

The raster counterpart to GeoPandas. Where GeoPandas handles points/lines/polygons, rasterio handles gridded data — DEMs, rainfall grids, interpolated piezometric surfaces, land cover. Under the hood a raster is just a NumPy array plus a transform (georeferencing) and a CRS, so everything from the NumPy sheet applies once the data is in memory.

---

## 1. Setup

```python
import rasterio
from rasterio.plot import show
import numpy as np
import matplotlib.pyplot as plt
```

---

## 2. Opening & Inspecting Rasters

```python
with rasterio.open('dem.tif') as src:
    print(src.width, src.height)      # columns, rows
    print(src.count)                  # number of bands
    print(src.crs)                    # coordinate reference system
    print(src.transform)              # affine transform (georeferencing)
    print(src.bounds)                 # BoundingBox(left, bottom, right, top)
    print(src.res)                    # (pixel_width, pixel_height)
    print(src.nodata)                 # nodata sentinel value, e.g. -9999
    print(src.dtypes)                 # dtype per band
    print(src.profile)                # all metadata as one dict — handiest single call
```

**Always use `with rasterio.open(...) as src:`** — it guarantees the file handle closes properly, same reasoning as file handling in plain Python.

---

## 3. Reading Data as Arrays

```python
with rasterio.open('dem.tif') as src:
    band1 = src.read(1)              # single band -> 2D array (rows, cols)
    all_bands = src.read()           # all bands -> 3D array (bands, rows, cols)
    masked = src.read(1, masked=True)   # returns a numpy masked array, nodata excluded
```

**Band indexing starts at 1, not 0** — this is the #1 rasterio surprise for anyone coming from NumPy/pandas habits. `src.read(1)` is the first band; there's no `src.read(0)`.

---

## 4. Writing Rasters

```python
profile = src.profile                    # start from an existing profile
profile.update(dtype=rasterio.float32, count=1, nodata=-9999)

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(array, 1)                  # write to band 1
```

**Whenever you create a new array (clip, resample, compute), the profile's `height`, `width`, and `transform` must match the new array's shape** — writing with a stale profile silently produces a file with wrong georeferencing (looks fine, opens fine, is spatially wrong).

---

## 5. CRS & Reprojecting

```python
from rasterio.warp import calculate_default_transform, reproject, Resampling

dst_crs = 'EPSG:32631'   # UTM zone 31N — northern Algeria

with rasterio.open('dem_wgs84.tif') as src:
    transform, width, height = calculate_default_transform(
        src.crs, dst_crs, src.width, src.height, *src.bounds)
    kwargs = src.meta.copy()
    kwargs.update({'crs': dst_crs, 'transform': transform, 'width': width, 'height': height})

    with rasterio.open('dem_utm.tif', 'w', **kwargs) as dst:
        for i in range(1, src.count + 1):
            reproject(
                source=rasterio.band(src, i),
                destination=rasterio.band(dst, i),
                src_transform=src.transform, src_crs=src.crs,
                dst_transform=transform, dst_crs=dst_crs,
                resampling=Resampling.bilinear
            )
```

Same rule as GeoPandas: **any distance/area/slope calculation on a raster needs a projected CRS in meters**, not geographic degrees.

---

## 6. Resampling

Resampling method depends on what the data *means* — this matters a lot in hydro/GIS work:

```python
Resampling.nearest      # categorical data: land use, soil type, geology class
Resampling.bilinear     # continuous data: DEM, temperature, rainfall
Resampling.cubic        # continuous data, smoother than bilinear, costs more compute
Resampling.average      # downsampling continuous data (e.g. coarsening a DEM), avoids aliasing
```

```python
# Resample in place to a new resolution using calculate_default_transform's shape logic,
# or specify an explicit scale factor:
new_height = int(src.height * (src.res[0] / target_res))
new_width = int(src.width * (src.res[1] / target_res))
data = src.read(
    out_shape=(src.count, new_height, new_width),
    resampling=Resampling.bilinear
)
```

**Using `nearest` on a DEM (or `bilinear` on a categorical land-use map) is a subtle, easy-to-miss mistake** — the output looks fine visually but corrupts the values in ways that show up later as bad slope calculations or blended land-use classes.

---

## 7. Clipping/Masking with a Vector Boundary

The most common raster operation in a hydro/GIS pipeline: cut a DEM or rainfall grid down to a watershed or study area.

```python
from rasterio.mask import mask
import geopandas as gpd

watershed = gpd.read_file('watershed.gpkg')

with rasterio.open('dem.tif') as src:
    watershed = watershed.to_crs(src.crs)          # match CRS first — critical
    out_image, out_transform = mask(src, watershed.geometry, crop=True)
    out_meta = src.meta.copy()

out_meta.update({
    'height': out_image.shape[1],
    'width': out_image.shape[2],
    'transform': out_transform
})

with rasterio.open('dem_clipped.tif', 'w', **out_meta) as dst:
    dst.write(out_image)
```

**`crop=True` matters** — without it, `mask()` returns an array the same size as the input with everything outside the boundary set to nodata, rather than actually trimming the extent down.

---

## 8. Windowed Reading (Large Rasters)

For rasters too large to comfortably load fully into memory (regional DEMs, national rainfall grids):

```python
from rasterio.windows import Window, from_bounds

with rasterio.open('big_dem.tif') as src:
    window = Window(col_off=0, row_off=0, width=1000, height=1000)
    subset = src.read(1, window=window)

    # Window from geographic bounds instead of pixel offsets
    window = from_bounds(minx, miny, maxx, maxy, src.transform)
    subset = src.read(1, window=window)
```

---

## 9. Merging/Mosaicking Tiles

```python
from rasterio.merge import merge

file_list = ['tile1.tif', 'tile2.tif', 'tile3.tif']
sources = [rasterio.open(f) for f in file_list]

mosaic, out_transform = merge(sources)

out_meta = sources[0].meta.copy()
out_meta.update({
    'height': mosaic.shape[1],
    'width': mosaic.shape[2],
    'transform': out_transform
})

with rasterio.open('mosaic.tif', 'w', **out_meta) as dst:
    dst.write(mosaic)

for s in sources:
    s.close()
```

Common when SRTM/ASTER DEM tiles or satellite scenes come split across multiple files covering your study area.

---

## 10. Coordinate ↔ Pixel Transforms

```python
with rasterio.open('dem.tif') as src:
    x, y = src.xy(row, col)          # pixel (row, col) -> geographic (x, y)
    row, col = src.index(x, y)       # geographic (x, y) -> pixel (row, col)
```

**Order matters and is easy to mix up:** rasterio arrays are indexed `[row, col]` (i.e. `[y, x]`), matching NumPy convention — the opposite of the `(x, y)` order geographic coordinates are usually given in. `src.xy()`/`src.index()` exist specifically so you don't have to do this conversion by hand with the transform.

---

## 11. Sampling Raster Values at Points

Extremely common in hydro work — e.g. getting DEM elevation, or an interpolated piezometric-surface value, at each well location.

```python
coords = [(x1, y1), (x2, y2), (x3, y3)]     # list of (x, y) in the raster's CRS

with rasterio.open('dem.tif') as src:
    values = [v[0] for v in src.sample(coords)]   # elevation at each point

# Typical pattern: sample at points from a GeoDataFrame
wells = wells.to_crs(src.crs)                       # match CRS first
coords = [(geom.x, geom.y) for geom in wells.geometry]
wells['elevation'] = [v[0] for v in src.sample(coords)]
```

---

## 12. Zonal Statistics

Rasterio itself doesn't compute zonal stats directly — combine `rasterio.mask` with NumPy, or use the `rasterstats` package (built on rasterio):

```python
from rasterstats import zonal_stats

stats = zonal_stats(watersheds, 'dem.tif', stats=['mean', 'min', 'max', 'std'])
watersheds['mean_elev'] = [s['mean'] for s in stats]
watersheds['max_elev'] = [s['max'] for s in stats]
```

```python
# Manual equivalent using mask() + numpy, when you need custom logic beyond rasterstats
out_image, _ = mask(src, [watershed_geom], crop=True, nodata=src.nodata)
valid = out_image[out_image != src.nodata]
mean_elev = valid.mean()
```

---

## 13. Raster Algebra / Band Math

```python
with rasterio.open('dem.tif') as src:
    dem = src.read(1).astype(float)
    profile = src.profile

# Slope via numpy gradient (rough estimate — good enough for quick analysis)
dx, dy = np.gradient(dem, src.res[0], src.res[1])
slope_deg = np.arctan(np.sqrt(dx**2 + dy**2)) * (180 / np.pi)

# Combining two rasters (must have identical shape, transform, CRS — resample first if not)
rainfall = rasterio.open('rainfall.tif').read(1).astype(float)
runoff_index = rainfall / (dem + 1)   # illustrative — align rasters before any such combination
```

**Two rasters must share identical shape, transform, and CRS before elementwise combination** — mismatched grids give either a shape error or, worse, silently misaligned math if shapes happen to match by coincidence. Reproject/resample one onto the other's grid first (`rasterio.warp.reproject` with the target's transform).

---

## 14. NoData Handling

```python
with rasterio.open('dem.tif') as src:
    data = src.read(1)
    nodata_val = src.nodata

    masked_data = np.ma.masked_equal(data, nodata_val)   # numpy masked array
    valid_mean = masked_data.mean()                        # nodata excluded automatically

    # Or read directly as masked
    masked_data = src.read(1, masked=True)
```

**Forgetting to exclude nodata (often `-9999` or similar) before computing statistics is a classic silent bug** — a mean or min pulled down by thousands of `-9999` fill values still looks like a plausible-ish number, which makes it easy to miss.

---

## 15. Terrain Derivatives & Where Rasterio's Scope Ends

Rasterio handles I/O, reprojection, clipping, and basic array math. **Flow direction, flow accumulation, and watershed delineation from a DEM are hydrology-specific algorithms that live outside rasterio** — in packages like `pysheds`, `richdem`, or `WhiteboxTools`:

```python
# Basic hillshade (illustrative — for real terrain analysis, richdem/pysheds are the right tool)
def hillshade(dem, azimuth=315, angle_altitude=45):
    dx, dy = np.gradient(dem)
    slope = np.pi/2 - np.arctan(np.sqrt(dx**2 + dy**2))
    aspect = np.arctan2(-dx, dy)
    azimuth_rad = np.radians(360 - azimuth)
    altitude_rad = np.radians(angle_altitude)
    shaded = np.sin(altitude_rad) * np.sin(slope) + \
             np.cos(altitude_rad) * np.cos(slope) * np.cos(azimuth_rad - aspect)
    return shaded
```

```python
# For actual watershed delineation, D8 flow direction, flow accumulation:
# import pysheds.grid   -> Grid.from_raster(), grid.flowdir(), grid.accumulation(), grid.catchment()
# This is the natural next tool once a DEM is cleaned/clipped via rasterio.
```

---

## 16. Visualization

```python
with rasterio.open('dem.tif') as src:
    show(src, cmap='terrain', title='DEM')
    show((src, 1), cmap='Blues')       # explicit band

fig, ax = plt.subplots(figsize=(10, 8))
show(src, ax=ax, cmap='terrain')
ax.set_title('Elevation')
```

---

## 17. Performance & Best Practices

- **Read only what you need.** Use windowed reading for large regional/national rasters instead of `src.read()` on the whole file.
- **Match grids before combining rasters.** Reproject/resample onto a common transform and shape before any band math between two datasets.
- **Choose resampling method by data type** — `nearest` for categorical, `bilinear`/`cubic`/`average` for continuous.
- **Close file handles** — use the `with` context manager; leaving files open (especially many at once, e.g. during mosaicking) can exhaust OS file handles.
- **Keep dtype intentional.** Reading a `uint8` land-cover raster into `float` for math is fine; writing `float64` results back into a profile still declared `uint8` silently truncates/corrupts values — update `profile['dtype']` before writing.
- **Cloud-Optimized GeoTIFF (COG)** format is worth knowing about if working with large DEMs or satellite imagery — enables windowed reads over HTTP without downloading the whole file.

---

## 18. Common Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `IndexError` reading a band | Used `src.read(0)` | Bands are 1-indexed: `src.read(1)` |
| Output raster looks shifted/misaligned in GIS software | Wrote with stale `transform`/`height`/`width` in the profile after a clip/resample | Update `profile` with the new array's actual shape and transform before writing |
| Statistics (mean, min) look implausibly low/high | NoData sentinel (e.g. `-9999`) included in the calculation | Use `masked=True` on read, or mask nodata manually before stats |
| `mask()` output is same size as input, not cropped | Forgot `crop=True` | Pass `crop=True` to `rasterio.mask.mask()` |
| Reprojected raster looks blocky where it shouldn't (or blurred where it shouldn't) | Wrong `Resampling` method for the data type | `nearest` for categorical, `bilinear`/`cubic` for continuous |
| Band math between two rasters throws a shape error, or gives silently wrong results | Rasters have different transform/resolution/extent | Reproject/resample both onto the same grid first |
| `MemoryError` on a large raster | Reading the entire file into memory at once | Use windowed reading (`Window`, `from_bounds`) |

---

## 19. Fast Recall Block

```python
with rasterio.open('dem.tif') as src:
    profile = src.profile
    data = src.read(1, masked=True)                     # nodata-safe read
    x, y = src.xy(row, col)                              # pixel -> geographic
    values = [v[0] for v in src.sample(coords)]           # sample at points

out_image, out_transform = mask(src, geoms, crop=True)   # clip to boundary
profile.update(height=out_image.shape[1], width=out_image.shape[2], transform=out_transform)

zonal_stats(watersheds, 'dem.tif', stats=['mean', 'max'])  # zonal stats bridge
```
