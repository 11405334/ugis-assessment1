"""
Understanding GIS: Assessment 1
@Tasmia Chowdhury [11405334]
"""
from time import perf_counter

# set start time
start_time = perf_counter()    

# --- NO CODE ABOVE HERE ---


''' --- ALL CODE MUST BE INSIDE HERE --- '''

# libraries to measure border
from time import perf_counter
from geopandas import read_file, GeoSeries
from pyproj import Geod
import shapely

#libraries for map

from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.pyplot import subplots, title, savefig
from matplotlib.lines import Line2D
from matplotlib.patches import Patch 


# load shapefile data containing country shapes
world = read_file("data/natural-earth/ne_10m_admin_0_countries.shp")

# print world data columns so we can look at which one to choose

# get list of country names
names = world['NAME_EN']
distances = []
#definining two seprate countries
country_a = None
country_b = None
#begin lloop to check which countries intersect and have a shared border
for a, country_a in world.iterrows():
      for b, country_b in world.iterrows():
#only check pairs which intersect eachother
            if a < b and country_a.geometry.intersects(country_b.geometry):
                borders = country_a.geometry.intersection(country_b.geometry)
                if borders.length > 0:
                    g = Geod(ellps='WGS84')
                    cumulative_length = 0
                    
                    if borders.geom_type == "MultiLineString":
                      segments = list(borders.geoms) 
                    else: segments = [borders]

                    for segment in segments:
                        if segment.geom_type == "LineString":
                            if segment.geom_type == "LineString" and len(segment.coords) >= 2:
                                start_longitude = segment.coords[0][0]
                                start_latitude = segment.coords[0][1]
                                end_longitude = segment.coords[1][0]
                                end_latitude = segment.coords[1][1]
                                cumulative_length += g.geometry_length(segment)
                                distances.append((cumulative_length, country_a['NAME_EN'], country_b['NAME_EN']))
#calculate minimum border distance                                
minimum_distance = min(distances)
#print minimum border distance                              
print (minimum_distance)
# set projection for map 
equal_area = "+proj=laea +lon_0=117.1582031 +lat_0=0 +datum=WGS84 +units=m +no_defs"
# open the graticule dataset
graticule = read_file("data/natural-earth/ne_110m_graticules_5.shp")

# create map axis object
my_fig, my_ax = subplots(1, 1, figsize=(16, 10))

# remove axes
my_ax.axis('off')

# set title
title = (f"The shortest international border is {cumulative_length / 1000:.2f} km long.")

# project border
border_series = GeoSeries(borders, crs=world.crs).to_crs(equal_area)

# extract the bounds from the (projected) GeoSeries Object
minx, miny, maxx, maxy = border_series.geometry.iloc[0].bounds

# set bounds (10000m buffer around the border itself, to give us some context)
buffer = 10000
my_ax.set_xlim([minx - buffer, maxx + buffer])
my_ax.set_ylim([miny - buffer, maxy + buffer])

mys = world[world['NAME_EN'] == 'Malaysia']
idn = world[world['NAME_EN'] == 'Indonesia']

# plot data
mys.to_crs(equal_area).plot(
    ax = my_ax,
    color = '#ccebc5',
    edgecolor = '#4daf4a',
    linewidth = 0.5,
    )
idn.to_crs(equal_area).plot(
    ax = my_ax,
    color = '#fed9a6',
    edgecolor = '#ff7f00',
    linewidth = 0.5,
    )
border_series.plot(     # note that this has already been projected above!
    ax = my_ax,
    color = '#984ea3',
    linewidth = 2,
    )
graticule.to_crs(equal_area).plot(
    ax=my_ax,
    color='grey',
    linewidth = 1,
    )

# save the result
savefig('out/2.png', bbox_inches='tight')

# add north arrow
x, y, arrow_length = 0.98, 0.99, 0.1
my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
	arrowprops=dict(facecolor='black', width=5, headwidth=15),
	ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

# add scalebar
my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower left", length_fraction=0.25))
print("done!")

# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")