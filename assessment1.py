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
for a, country_a in world.iterrows():
      for b, country_b in world.iterrows():
            if country_a.geometry.touches(country_b.geometry):
                print(country_a['NAME_EN'],'touches',country_b['NAME_EN'])
                borders = (country_a).intersection(country_b)
                print (borders(country_a),country_b)
                
                
            
                

# --- NO CODE BELOW HERE ---

# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")