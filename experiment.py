import geopandas as gpd

rivers = gpd.read_file("/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/global_streams_simplified.gpkg")

print(len(rivers))