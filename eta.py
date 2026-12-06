import csv
from itertools import pairwise
from datetime import datetime

# This code takes a current row and use it to find the current and next stop's distance and time data.

# This function will come in handy for converting the given time format of "h:m:s" to "h.m" so it can be used in calculations later
def clean_times(time_input):
    for i in time_input:
        if isinstance == str:
            clean_time = i.replace(":", ".")
            clean_time = clean_time[:5]
    return float

# Opens the stop_times file
with open("GTFS/stop_times.txt", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for current_row, next_row in pairwise(reader):
        trip_id = current_row["trip_id"]
        sequence = int(current_row["stop_sequence"])
        shape_dist_traveled = current_row["shape_dist_traveled"]
        current_distance = float(current_row["shape_dist_traveled"])
        next_distance = float(next_row["shape_dist_traveled"])
        time1 = current_row["departure_time"]
        time2 = next_row["arrival_time"]
        departure = clean_times(time1)
        arrival = clean_times(time2)
#
    def eta_calculator(current_distance, next_distance, arrival, departure):
        displacement = next_distance - current_distance
        time_change = arrival - departure
        current_time_stats = datetime.now()
        current_time = current_time_stats.time()
        eta = clean_times(current_time) + time_change
        return f"Trip Id: {trip_id}, Distance to Next Stop: {displacement}, Time to next stop: {time_change} Eta: {eta}"
