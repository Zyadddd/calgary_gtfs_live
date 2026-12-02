import csv
from TransitRoute import Stop
from btr_static_data_parsing import trip_ids_by_route, BRT_list

# 1. Pick one trip for each route
trip_for_route = {}
for route_id in trip_ids_by_route:
    trip_list = list(trip_ids_by_route[route_id])   # set -> list
    trip_for_route[route_id] = trip_list[0]         # take the first one

# 2. Make a list of just those chosen trips
wanted_trips = []
for route_id in trip_for_route:
    wanted_trips.append(trip_for_route[route_id])

# 3. Read stop_times.txt, keeping only rows for those trips
rows_by_trip = {}
for trip_id in wanted_trips:
    rows_by_trip[trip_id] = []

with open("GTFS/stop_times.txt", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        trip_id = row["trip_id"]
        if trip_id in wanted_trips:
            sequence = int(row["stop_sequence"])
            stop_id = row["stop_id"]
            rows_by_trip[trip_id].append((sequence, stop_id))

# 4. Turn stops.txt into a dict: stop_id -> Stop object
all_stops = {}
with open("GTFS/stops.txt", "r", encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        stop_id = row["stop_id"]
        name = row["stop_name"]
        lat = float(row["stop_lat"])
        lon = float(row["stop_lon"])
        all_stops[stop_id] = Stop(stop_id, name, lat, lon)

# 5. Give each route its stops, in order
for route in BRT_list:
    trip_id = trip_for_route[route.route_id]
    pairs = rows_by_trip[trip_id]
    pairs.sort()                         # sorts by stop_sequence
    stop_list = []
    for sequence, stop_id in pairs:
        stop_list.append(all_stops[stop_id])
    route.stops = stop_list