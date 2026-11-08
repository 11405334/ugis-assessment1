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
distances = [0]
for a, country_a in world.iterrows():
      for b, country_b in world.iterrows():
            if country_a.geometry.touches(country_b.geometry):
                print(country_a['NAME_EN'],'touches',country_b['NAME_EN'])
                borders = country_a.geometry.intersection(country_b.geometry)
                if borders.length > 0:
                    g = Geod(ellps='WGS84')
                    for segment in borders.geoms:
                        start_longitude = segment.coords[0][0]
                        start_latitude = segment.coords[0][1]
                        end_longitude = segment.coords[1][0]
                        end_latitude = segment.coords[1][1]
                        print(f"from:{segment.coords[0]}\tto:{segment.coords[1]}")
                        distance = g.inv(start_longitude, start_latitude, end_longitude, end_latitude)[2]
                        print (distance)
                        distances.append((g.inv(start_longitude, start_latitude, end_longitude, end_latitude)[2], country_a['NAME_EN'], country_b['NAME_EN']))
print(f"Minimum border distance: {min(distances)[0]:,.0f}m.")

                        
                        
                        
# --- NO CODE BELOW HERE ---

# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")