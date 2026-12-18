import geopandas as gpd
from shapely.geometry import LineString
from pathlib import Path
# إنشاء بيانات الأنابيب (إحداثيات افتراضية)
data = {
    'pipe_id': [1, 2, 3],
    'diameter': [1.0, 0.8, 1.2],  # بالامتار
    'water_depth': [0.4, 0.6, 0.3], # الارتفاع h
    'geometry': [
        LineString([(3.0, 36.0), (3.1, 36.1)]), # أنبوب 1
        LineString([(3.1, 36.1), (3.2, 36.0)]), # أنبوب 2
        LineString([(3.2, 36.0), (3.3, 36.2)])  # أنبوب 3
    ]
}

# تحويلها إلى GeoDataFrame وحفظها
gdf = gpd.GeoDataFrame(data, crs="EPSG:4326")

BASE_DIR=Path(__file__).resolve().parent
DATA_FILE=(BASE_DIR/"pipes_network.json")

gdf.to_file(DATA_FILE, driver='GeoJSON')

assert DATA_FILE.exists() , "File did not created"
