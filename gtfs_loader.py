
import requests
import json
from datetime import datetime
from TransitRoute import Vehicle
from google.transit import gtfs_realtime_pb2
from btr_static_stops_parsing import all_stops

live_feed = "https://calgary.ca"

with open("vehiclepositions.pb", "rb") as file:
    feed_data = file.read()


response = requests.get(live_feed, timeout=30)
response.raise_for_status()

feed = gtfs_realtime_pb2.FeedMessage()
# feed.ParseFromString(response.content)
feed.ParseFromString(feed_data)

# timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# filename = f"feed_snapshot_{timestamp}.json"
# with open(filename, "w", encoding="utf-8") as f:
#     json.dump(feed_data, f, indent=2, ensure_ascii=False)

stops = all_stops

vehicles = []
for entity in feed.entity[:5]:
    position = entity.vehicle
    details = position.vehicle
    vehicle = Vehicle(vehicle_id=details.id, 
                      name=details.label, 
                      lat=position.position.latitude, 
                      long=position.position.longitude, 
                      next_stop="")
    if vehicle.lat and vehicle.long in stops:
        target_id = vehicle.vehicle_id
        for stop_id in stops:
            if stop_id == target_id:
                vehicle.name = target_id
                break
    vehicles.append(vehicle)
                
print(vehicles)