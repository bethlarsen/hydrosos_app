import geopandas as gpd
import pandas as pd
from pathlib import Path

folder = Path("/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/hydrobasins/hydrobasinslevel4")

shapefiles = list(folder.rglob("*.shp"))

gdfs = []

for shp in shapefiles:
    print(f"Reading {shp.name}")
    gdf = gpd.read_file(shp)
    gdfs.append(gdf)

global_basins = gpd.GeoDataFrame(
    pd.concat(gdfs, ignore_index=True),
    crs=gdfs[0].crs
)

print(f"Total basins: {len(global_basins)}")

global_basins.to_file(
    "/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/hydrobasins/hydrobasins_level4_global.gpkg",
    driver="GPKG"
)

global_basins.to_parquet(
    "/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/hydrobasins/hydrobasins_level4_global.parquet"
)