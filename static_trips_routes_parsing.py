from TransitRoute import BusRoute, TrainRoute
from Opener import Opener

"""
Opening Smaller Files (routes.txt,trips.txt)
Can be loaded onto memory all at once
Opener class Arugments: file_name 

"""

#1. Open routes.txt and store the column indeces for the values we want as variables
routes = Opener("routes.txt")
routes.open_file()
header = [h.strip() for h in routes.rows[0].split(",")] #split the column names/keys into a list
route_id_col = header.index("route_id") #index of the column containing "route_id"
route_name_col = header.index("route_long_name") #index of the column containing "route_long_name"

#1.1 Create Empty lists to store BusRoute and TrainRoute objects
BRT_list = []
CTRAIN_list = []

#1.2  iterate through the rows of routes.txt and create a BusRoute instance for every BRT route
for row in routes.rows[1:]:
    cell = row.split(sep=",")
    try:
        if "MAX" in cell[route_name_col]:
            BRT_list.append(BusRoute(cell[route_id_col],cell[route_name_col],None))
        elif "CTrain"in cell[route_name_col]:
            CTRAIN_list.append(TrainRoute(cell[route_id_col],cell[route_name_col],None))
    except IndexError:
        pass

#2. Open trips.txt and store the column indeces for the values we want as variables
trips = Opener("trips.txt")
trips.open_file()
header = [h.strip() for h in trips.rows[0].split(",")] #list of column keys
route_col = header.index("route_id") #index of the column containing "route_id"
trip_col = header.index("trip_id") #index of the column containing "trip_id"

#2.1 Create Dictionaries Pairing bus/ctrain routes with all associated trip_ids
trip_ids_by_route = {bus.route_id: set() for bus in BRT_list} | {train.route_id: set() for train in CTRAIN_list}

#2.2 iterate through the rows of trips.txt and add the trips to the dictionary with route_id as key trip_ids_by_route
for row in trips.rows[1:]:
    cell = row.split(sep=",") #split rows into cells to add the cell with the desired column index
    if len(cell) <= max(route_col, trip_col): # if the end of file is reached
        continue                       # blank line at the end of the file
    route_id = cell[route_col]
    if route_id in trip_ids_by_route:  # exact match against the dict's keys
        trip_ids_by_route[route_id].add(cell[trip_col])