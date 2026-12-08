from static_stops_parsing import CTRAIN_list,BRT_list,all_stops
from live_feed import get_vehicles

# searches through the route coninously updating the closest stops index
def nearest_stop_index(route, lat, lon):
    best_index = 0  #place holder updates as a better distance is found
    best_dist = float(10000000)
    for i, stop in enumerate(route.stops):
        dist = (stop.lat - lat) ** 2 + (stop.lon - lon) ** 2
        if dist < best_dist:
            best_dist = dist
            best_index = i
    return best_index


def index_of_station(route, target_stop, max_dist=0.0005):
    index = nearest_stop_index(route, target_stop.lat, target_stop.lon)
    stop = route.stops[index]
    dist = (stop.lat - target_stop.lat) ** 2 + (stop.lon - target_stop.lon) ** 2
    if dist <= max_dist ** 2:
        return index
    return None 

