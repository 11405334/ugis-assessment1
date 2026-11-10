"""
Understanding GIS: Assessment 1
@Tasmia Chowdhury [11405334]
"""
from time import perf_counter

# set start time
start_time = perf_counter()    

# --- NO CODE ABOVE HERE ---


''' --- ALL CODE MUST BE INSIDE HERE --- '''

# import libraries we will use
from time import perf_counter
from geopandas import read_file
from geopandas import read_file, GeoSeries
from pyproj import Geod
import shapely

# load shapefile data
world = read_file("data/natural-earth/ne_10m_admin_0_countries.shp")

# print world data columns so we can look at which one to choose

# english names as a variable
names = world['NAME_EN']
distances = []
country_a = None
country_b = None
for a, country_a in world.iterrows():
      for b, country_b in world.iterrows():
            if country_a.geometry.intersects(country_b.geometry):
                borders = country_a.geometry.intersection(country_b.geometry)
                if borders.length > 0:
                    g = Geod(ellps='WGS84')
                    cumulative_length = 0
                    
                    if borders.geom_type in ["MultiLineString"]:
                       segments = list(borders.boundary.geoms)
                    else:
                           segments = [borders.boundary]

                    for segment in segments:
                        if segment.geom_type == "LineString":
                            if segment.geom_type == "LineString" and len(segment.coords) >= 2:
                                start_longitude = segment.coords[0][0]
                                start_latitude = segment.coords[0][1]
                                end_longitude = segment.coords[1][0]
                                end_latitude = segment.coords[1][1]
                                distance = g.inv(start_longitude, start_latitude, end_longitude, end_latitude)[2]
                                distances.append(distance)
minimum_borders = min(distances)
print (minimum_borders)



                               



# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")