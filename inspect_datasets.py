import geopandas as gpd

basins = gpd.read_file('/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/hydrobasins/hydrobasins_level4_global.gpkg')
rivers = gpd.read_file("/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/global_streams_simplified.gpkg")
pour_points = gpd.read_file('/Users/bethlarsen/Downloads/Hydro Lab/hybas_pour_lev04_v1_shp/hybas_pour_lev04_v1.shp')

print("HydroBASINS columns:")
print(basins.columns.tolist())

print("\nGEOGloWS columns:")
print(rivers.columns.tolist())

print("Pour points columns:")
print(pour_points.columns.tolist())

print(basins.crs)
print(rivers.crs)
print(pour_points.crs)