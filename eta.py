import csv
from itertools import pairwise

# This code takes a current row and use it to find the current and next stop's distance and time data.


with open("GTFS/stop_times.txt", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    def clean_times(time_input):
        for i in time_input:
            if isinstance == str:
                clean_time = i.replace(":", ".")
                clean_time = clean_time[:5]
        return None

    for current_row, next_row in pairwise(reader):
        trip_id = current_row["trip_id"]
        sequence = int(current_row["stop_sequence"])
        shape_dist_traveled = current_row["shape_dist_traveled"]
        current_stop_distance = float(current_row["shape_dist_traveled"])
        next_stop_distance = float(next_row["shape_dist_traveled"])
        time1 = current_row["departure_time"]
        time2 = next_row["arrival_time"]
        new_departure = clean_times(time1)
        new_arrival = clean_times(time1)