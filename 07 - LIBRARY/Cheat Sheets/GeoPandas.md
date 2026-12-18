# GeoPandas Cheat Sheet — Data Analyst, Hydrology & GIS Reference

GeoPandas = pandas + shapely geometry. Everything from the pandas cheat sheet (`.loc`, `groupby`, `merge`) still works — a `GeoDataFrame` is a `DataFrame` with a `geometry` column and a CRS bolted on. This sheet focuses on the spatial layer on top, with hydro/GIS-flavored examples (wells, watersheds, rivers, aquifers) throughout.

---

## 1. Setup

```python
import geopandas as gpd
import pandas as pd
import shapely
from shapely.geometry import Point, LineString, Polygon
import matplotlib.pyplot as plt
```

---

## 2. Reading & Writing Spatial Data

```python
gdf = gpd.read_file('watersheds.shp')
gdf = gpd.read_file('wells.geojson')
gdf = gpd.read_file('data.gpkg', layer='aquifers')     # GeoPackage with multiple layers
gdf = gpd.read_postgis('SELECT * FROM stations', con=engine, geom_col='geom')

gdf.to_file('out.shp')
gdf.to_file('out.geojson', driver='GeoJSON')
gdf.to_file('out.gpkg', layer='watersheds', driver='GPKG')   # GeoPackage preferred over shapefile
gdf.to_postgis('table_name', con=engine, if_exists='replace')

# List layers in a multi-layer file before reading
gpd.list_layers('data.gpkg')
```

**Prefer GeoPackage (`.gpkg`) over shapefile** for new work — single file, no 2GB limit, no 10-character field-name truncation, supports multiple layers.

---

## 3. GeoDataFrame Basics & CRS

```python
gdf.geometry              # the active geometry column
gdf.crs                   # current coordinate reference system
gdf.total_bounds          # [minx, miny, maxx, maxy] of the whole layer
gdf.geom_type             # Point / LineString / Polygon per row

# Setting vs reprojecting — these are NOT the same operation
gdf = gdf.set_crs('EPSG:4326')          # declare CRS when none is set (no data change)
gdf = gdf.to_crs('EPSG:32631')          # reproject coordinates (UTM zone 31N — northern Algeria)
```

**The single most important rule in this whole sheet:** geographic CRS (like EPSG:4326, lat/lon in degrees) is for storage and display. Any area, length, distance, or buffer calculation needs a **projected** CRS (like a local UTM zone) in meters — otherwise you get numbers that look plausible but are wrong. `to_crs()` before any measurement.

```python
# Quick sanity check: does this CRS use degrees or meters?
gdf.crs.axis_info[0].unit_name    # 'degree' or 'metre'
```

---

## 4. Creating Geometries

```python
# From x/y columns (e.g. well coordinates in a CSV)
df = pd.read_csv('wells.csv')     # has 'lon', 'lat' columns
gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.lon, df.lat), crs='EPSG:4326')

# Manually
Point(-0.6, 35.7)
LineString([(-0.6, 35.7), (-0.5, 35.8)])
Polygon([(-0.6, 35.7), (-0.5, 35.7), (-0.5, 35.8), (-0.6, 35.8)])

# From WKT strings (common when data comes from a database export)
gpd.GeoSeries.from_wkt(df['wkt_column'])
```

---

## 5. Geometric Properties & Operations

```python
gdf.geometry.area              # requires projected CRS to be meaningful (m²)
gdf.geometry.length            # perimeter or line length (m, in projected CRS)
gdf.geometry.centroid          # center point of each geometry
gdf.geometry.bounds             # per-row minx, miny, maxx, maxy
gdf.geometry.convex_hull

gdf.geometry.buffer(500)        # 500 m buffer around each geometry (projected CRS!)
gdf.geometry.simplify(tolerance=10)   # reduce vertex count, e.g. simplifying a river line

# Coordinates out of geometry (handy for exporting back to CSV)
gdf['lon'] = gdf.geometry.x
gdf['lat'] = gdf.geometry.y
```

---

## 6. Spatial Predicates & Relationships

```python
gdf1.intersects(gdf2)      # boolean: do geometries overlap at all
gdf1.within(gdf2)          # boolean: is gdf1 geometry fully inside gdf2 geometry
gdf1.contains(gdf2)        # opposite of within
gdf1.touches(gdf2)         # share a boundary but don't overlap
gdf1.crosses(gdf2)         # e.g. a river crossing a watershed boundary

# Example: which wells fall inside a given watershed polygon
watershed_geom = watersheds.loc[watersheds['name'] == 'Oued Seybouse', 'geometry'].iloc[0]
wells_inside = wells[wells.within(watershed_geom)]
```

---

## 7. Spatial Joins

The spatial equivalent of `pd.merge()` — join two layers based on geometric relationship instead of a shared key column.

```python
# Assign each well to the watershed it falls inside
wells_with_watershed = gpd.sjoin(wells, watersheds, how='left', predicate='within')

# Other predicates: 'intersects', 'contains', 'touches', 'crosses'
gpd.sjoin(points, polygons, how='inner', predicate='intersects')

# Nearest join (needs geopandas >= 0.10) — e.g. nearest rainfall station to each well
gpd.sjoin_nearest(wells, rainfall_stations, distance_col='dist_to_station')
```

**Both layers must share the same CRS before a spatial join** — GeoPandas will not silently reproject for you; mismatched CRS gives wrong or empty results, not an error.

---

## 8. Overlay Operations (Clip, Intersect, Union, Difference)

```python
gpd.overlay(aquifers, watersheds, how='intersection')   # parts of aquifers within each watershed
gpd.overlay(a, b, how='union')
gpd.overlay(a, b, how='difference')                       # a minus the overlapping part of b

# Clip — cut a layer down to a boundary (very common: clip wells to study area)
wells_clipped = gpd.clip(wells, study_area_boundary)
```

`gpd.clip()` is usually what you want for "cut layer A to the extent of layer B" — it's faster and simpler than `overlay(how='intersection')` when you just need to trim, not compute attribute combinations.

---

## 9. Distance & Nearest Neighbor

```python
# Distance from each well to a single reference point/line (projected CRS!)
wells['dist_to_river'] = wells.geometry.distance(river_line.geometry.iloc[0])

# Nearest feature in another layer, with distance
from shapely.ops import nearest_points
nearest_geom = nearest_points(well_point, river_gdf.unary_union)[1]

# Vectorized nearest-neighbor join (fast, preferred over looping)
gpd.sjoin_nearest(wells, gauge_stations, distance_col='distance_m')
```

---

## 10. Dissolve & Aggregation

The spatial equivalent of `groupby().agg()` — merges geometries that share an attribute value into one, while aggregating other columns.

```python
# Merge sub-watershed polygons into one polygon per main basin, summing area
basins = watersheds.dissolve(by='basin_name', aggfunc={'area_km2': 'sum'})

# Dissolve everything into a single geometry (no grouping column)
study_area = parcels.dissolve()
```

---

## 11. Plotting & Maps

```python
gdf.plot()
gdf.plot(column='discharge', cmap='Blues', legend=True)   # choropleth by value
gdf.plot(column='aquifer_type', categorical=True, legend=True)

# Multiple layers on one map
fig, ax = plt.subplots(figsize=(10, 10))
watersheds.plot(ax=ax, color='lightgrey', edgecolor='black')
rivers.plot(ax=ax, color='blue', linewidth=1)
wells.plot(ax=ax, color='red', markersize=10)
ax.set_title('Wells and River Network')

# Basemap tiles (needs `contextily` package, requires internet + projected CRS)
import contextily as cx
ax = gdf.to_crs(epsg=3857).plot(figsize=(10, 10))
cx.add_basemap(ax)
```

---

## 12. Rasters — Bridging to `rasterio`/`rioxarray`

GeoPandas is **vector-only** (points, lines, polygons). DEMs, rainfall grids, and interpolated groundwater surfaces are **rasters** — a different data model, handled by `rasterio` or `rioxarray`, not GeoPandas itself. They interoperate constantly in hydro/GIS pipelines:

```python
import rasterio
from rasterio.mask import mask

# Clip a DEM to a watershed boundary
with rasterio.open('dem.tif') as src:
    out_image, out_transform = mask(src, watershed.geometry, crop=True)

# Zonal statistics — e.g. mean elevation per watershed (needs `rasterstats` package)
from rasterstats import zonal_stats
stats = zonal_stats(watersheds, 'dem.tif', stats=['mean', 'min', 'max'])
watersheds['mean_elev'] = [s['mean'] for s in stats]
```

For a `hydrogis`-style pipeline, the typical pattern is: vector layers (wells, watershed boundaries) live in GeoPandas; raster layers (DEM, interpolated piezometric surface) live in rasterio/rioxarray/numpy arrays; `rasterstats.zonal_stats` and `rasterio.mask` are the usual bridge between the two.

---

## 13. Common Hydro/GIS Recipes

```python
# 1. Assign each well to its watershed and count wells per watershed
wells_ws = gpd.sjoin(wells, watersheds, how='left', predicate='within')
well_counts = wells_ws.groupby('watershed_name').size()

# 2. Nearest rainfall station to each well, with distance in meters
wells_proj = wells.to_crs('EPSG:32631')
stations_proj = rainfall_stations.to_crs('EPSG:32631')
nearest = gpd.sjoin_nearest(wells_proj, stations_proj, distance_col='dist_m')

# 3. Watershed area in km²
watersheds_proj = watersheds.to_crs('EPSG:32631')
watersheds['area_km2'] = watersheds_proj.geometry.area / 1e6

# 4. Buffer a river network for a riparian/protection zone
river_buffer = rivers.to_crs('EPSG:32631').geometry.buffer(100)   # 100 m buffer

# 5. Build a GeoDataFrame of piezometric levels from a CSV, ready for interpolation
piezo = gpd.GeoDataFrame(
    df, geometry=gpd.points_from_xy(df.lon, df.lat), crs='EPSG:4326'
).to_crs('EPSG:32631')
# From here, IDW/kriging interpolation (e.g. via `pykrige` or `scipy.interpolate`) turns
# these points into a continuous groundwater-level surface — that step happens outside
# GeoPandas, on the resulting raster/grid.
```

---

## 14. Performance & Best Practices

- **Reproject once, early, and keep working in a projected CRS** for the rest of the pipeline — repeated `to_crs()` calls scattered through the code are a common source of subtle bugs.
- **Spatial index is automatic** in modern GeoPandas (`sjoin`, `sjoin_nearest`, `clip` all use it) — you rarely need to build one manually, but it's why these operations scale to large layers instead of doing O(n²) comparisons.
- **Fix invalid geometries before overlay/dissolve operations** — self-intersecting polygons silently break these: `gdf.geometry = gdf.geometry.buffer(0)` is the classic (if slightly hacky) fix, or `gdf.geometry.make_valid()` in newer versions.
- **Simplify very detailed line/polygon layers** (e.g. a high-resolution river network) before plotting or heavy overlay work — `simplify()` cuts vertex count and speeds everything downstream.
- **GeoPackage over shapefile** for anything with long field names, large datasets, or multiple related layers.

---

## 15. Common Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| Area/length numbers look absurd (e.g. watershed area = 0.0003) | Still in geographic CRS (degrees), not projected | `to_crs()` to a metric CRS before measuring |
| Spatial join returns empty / all NaN on the right side | Two layers have different CRS | Check `.crs` on both, reproject to match before `sjoin` |
| `TopologyException` or silent wrong result on overlay/dissolve | Invalid geometry (self-intersection) | `gdf.geometry.buffer(0)` or `.make_valid()` |
| Buffer distance looks wrong (huge or tiny) | Buffering in a geographic CRS — buffer distance is interpreted in degrees, not meters | Reproject to a projected CRS first |
| Plot shows nothing / wrong extent | Empty geometries or CRS mismatch between layers on the same axes | Check `gdf.is_empty.sum()` and confirm both layers share a CRS before plotting together |
| `sjoin` duplicates rows | Left geometry intersects multiple right geometries (e.g. a well on a watershed boundary) | Expected behavior for `intersects`; use `within` for strict containment, or dissolve overlapping boundaries first |

---

## 16. Fast Recall Block

```python
gdf = gpd.read_file('data.gpkg', layer='wells')
gdf = gdf.to_crs('EPSG:32631')                                  # project before measuring
gdf['area_km2'] = gdf.geometry.area / 1e6
wells_in_ws = gpd.sjoin(wells, watersheds, predicate='within')  # spatial join
nearest = gpd.sjoin_nearest(wells, stations, distance_col='dist_m')
clipped = gpd.clip(wells, study_area)                            # trim to boundary
dissolved = watersheds.dissolve(by='basin_name', aggfunc='sum')  # merge by attribute
gdf.geometry = gdf.geometry.buffer(0)                            # fix invalid geometry
```
