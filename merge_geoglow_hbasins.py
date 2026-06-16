import geopandas as gpd

basins = gpd.read_file('/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/hydrobasins/hydrobasins_level4_global.gpkg')
rivers = gpd.read_file("/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/global_streams_simplified.gpkg")
pour_points = gpd.read_file('/Users/bethlarsen/Downloads/Hydro Lab/hybas_pour_lev04_v1_shp/hybas_pour_lev04_v1.shp')

matches = gpd.sjoin_nearest(
    pour_points,
    rivers,
    how="left",
    distance_col="distance"
)

print(matches.head())

print(matches["distance"].describe())

print("CRS:")
print(rivers.crs)
print("Length of pour points dataset:")
print(len(pour_points))
print("Length of matches dataset:")
print(len(matches))
