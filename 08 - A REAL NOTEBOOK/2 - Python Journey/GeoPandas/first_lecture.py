#%%
#=========================================================================
#                          SETTING THE EVIRONMENT              
#=========================================================================

import geopandas as gpd
from pathlib import Path
import sys
import numpy as np

BASE_DIR=Path(__file__).resolve().parent
INPUT_DIR=BASE_DIR/"data_files"/"input"/"pipes_network.json"
OUTPUT_DIR=BASE_DIR/"data_files"/"output"#/"pipes_network_treated"

OUTPUT_DIR.mkdir(parents=True,exist_ok=True)

PROJECTS_ROOT = BASE_DIR.parent.parent / "Projects" / "HydroCalculator"
sys.path.append(str(PROJECTS_ROOT))

data=gpd.read_file(INPUT_DIR)

import Open_Channel as oc

#=========================================================================
#                              CODING                         
#=========================================================================

utm_crs=data.estimate_utm_crs(datum_name="WGS 84")

gdf_utm=data.to_crs(utm_crs)

data["Rh"]=data.apply(lambda row:oc.Circle(height=row["water_depth"],diameter=row["diameter"]).hydraulic_radius
    ,axis=1)    


data["Status"]=np.where(data["Rh"] > 0.25,"Efficient","Check Slope")

data["Pipe_Length"]=gdf_utm.length

data["manning_n"] = np.where(
    data["diameter"] > 0.3,  # big pipes = smoother
    0.012,  # PVC/steel
    0.015   # small pipes = rougher
)

data["slope"] = 0.005

filter_=data[data["water_depth"] / data["diameter"]  > 2/3]

grouped=data["Rh"].groupby(data["Status"])
mean=grouped.agg(np.mean)

data["Flow"]=data.apply(lambda row : oc.Circle(height=row["water_depth"],diameter=row["diameter"]).flow(slope_I=row["slope"],manning_n=row["manning_n"]),
                        axis=1)






#=========================================================================
#                              EXPORTING                         
#=========================================================================


def export_data(data:gpd.GeoDataFrame):
    FILE_NAME="Treated_pipe_network"
    geojson_path = OUTPUT_DIR / f"{FILE_NAME}.geojson"
    excel_path = OUTPUT_DIR / f"{FILE_NAME}.xlsx"

    data.to_file(geojson_path,driver="GeoJSON")
    data.drop(columns="geometry").to_excel(excel_path,index=False)
    print(f"Done File save in {OUTPUT_DIR}")



export_data(data=data)