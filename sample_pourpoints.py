import geopandas as gpd

rivers = gpd.read_file("/Users/bethlarsen/Downloads/Hydro Lab/HydroSOSapp/global_streams_simplified.gpkg")
pour_points = gpd.read_file('/Users/bethlarsen/Downloads/Hydro Lab/hybas_pour_lev04_v1_shp/hybas_pour_lev04_v1.shp')


sample = pour_points.sample(1000, random_state=42)

sample_matches = gpd.sjoin_nearest(
    sample.to_crs("EPSG:6933"),
    rivers.to_crs("EPSG:6933"),
    how="left",
    distance_col="distance_m"
)

print(sample_matches["distance_m"].describe())