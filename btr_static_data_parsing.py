from TransitRoute import BusRoute, Stop
from Opener import Opener
from collections import defaultdict

"""
Opening Smaller Files (routes.txt,trips.txt)
Can be loaded onto memory all at once
Opener class Arugments: file_name 

"""
routes = Opener("routes.txt")
routes.open_file()
header = [h.strip() for h in routes.rows[0].split(",")]
route_id_col = header.index("route_id")
route_name_col = header.index("route_long_name")
BRT_list = []

for row in routes.rows[1:]:
    cell = row.split(sep=",")
    try:
        if "MAX" in cell[route_name_col]:
            BRT_list.append(BusRoute(cell[route_id_col],cell[route_name_col],None))
    except IndexError:
        pass

trips = Opener("trips.txt")
trips.open_file()
trip_ids_by_route = {bus.route_id: set() for bus in BRT_list}
header = [h.strip() for h in trips.rows[0].split(",")]
route_col = header.index("route_id")
trip_col = header.index("trip_id")

for row in trips.rows[1:]:
    cell = row.split(sep=",")
    if len(cell) <= max(route_col, trip_col):
        continue                       # blank line at the end of the file
    route_id = cell[route_col]
    if route_id in trip_ids_by_route:  # exact match against the dict's keys
        trip_ids_by_route[route_id].add(cell[trip_col])
