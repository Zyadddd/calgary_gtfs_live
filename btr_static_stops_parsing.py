import csv
from TransitRoute import Stop
from static_trips_routes_parsing import bus_trip_ids_by_route, BRT_list, train_trip_ids_by_route

# 1. Pick one trip for each route
trip_for_route = {}
for route_id in bus_trip_ids_by_route:
    trip_list = list(bus_trip_ids_by_route[route_id])   # set -> list
    trip_for_route[route_id] = trip_list[0]         # take the first one (assuming all trips have the same ammount of stops which they should)

# 2. Make a list of just those chosen trips
chosen_trips = []
for route_id in trip_for_route:
    chosen_trips.append(trip_for_route[route_id])

# 3. Read stop_times.txt, keeping only rows for those trips
rows_by_trip = {}
for trip_id in chosen_trips:
    rows_by_trip[trip_id] = []

# 3.1 Open stop_times.txt as a dictionary and itterate through the rows keeping sequence number and stop_id if the row matches the trip_id of one of chosen_trip
with open("GTFS/stop_times.txt", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        trip_id = row["trip_id"]
        if trip_id in chosen_trips:
            sequence = int(row["stop_sequence"])
            stop_id = row["stop_id"]
            rows_by_trip[trip_id].append((sequence, stop_id))

# 4. Open stops.txt as a Dictionary and itterate through the rows converting every row/stop_id into a Stop object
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

print(BRT_list[0].describe())