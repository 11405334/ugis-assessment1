"""
Understanding GIS: Assessment 1
@Tasmia Chowdhury [11405334]
"""
from time import perf_counter

# set start time
start_time = perf_counter()    

# --- NO CODE ABOVE HERE ---


''' --- ALL CODE MUST BE INSIDE HERE --- '''
from geopandas import read_file
from geopandas import read_file, GeoSeries
world = read_file("data/natural-earth/ne_10m_admin_0_countries.shp")
print(world.columns)
names = world['NAME_EN']
for country_a in world.interrows:
    for country_b in world.iterrows:
        if country_a touches (country_b):
            print ('NAME_EN'(country_a),(country_b))
            



# --- NO CODE BELOW HERE ---

# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")