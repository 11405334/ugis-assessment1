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
from pyproj import Geod
world = read_file("data/natural-earth/ne_10m_admin_0_countries.shp")
print(world.columns)
names = world['NAME_EN']
for a, country_a in world.iterrows():
      for b, country_b in world.iterrows():
            if country_a.geometry.touches(country_b.geometry):
                print(country_a['NAME_EN'],'touches',country_b['NAME_EN'])
                borders = country_a.geometry.intersection(country_b.geometry)
                print(borders)
                g = Geod(ellps='WGS84')
                    for segment in border.geoms:
                distance = g.inv(start_longitude, start_latitude, end_longitide, end_latitude)[2]
                print(distance)
                
                
            
                

# --- NO CODE BELOW HERE ---

# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")