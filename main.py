from TransitNetwork import TransitNetwork
from static_stops_parsing import CTRAIN_list,BRT_list,all_stops
from live_feed import get_vehicles


[float(stop.lat) for stop in CTRAIN_list[0].stops]
[float(stop.lon) for stop in CTRAIN_list[0].stops]
[stop.name for stop in CTRAIN_list[0].stops]