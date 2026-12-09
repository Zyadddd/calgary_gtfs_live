from TransitRoute import TransitRoute,Stop,Vehicle
from vehicle_distance_logic import index_of_station,nearest_stop_index
from collections import defaultdict,Counter
from exceptions import InvalidStopError
    
class TransitNetwork:
    def __init__(self,routes:list[TransitRoute],stops:list[Stop],vehicles:list[Vehicle]):
        self.routes = routes
        self.stops = stops
        self.vehicles = vehicles
        
        self.stops_by_name = {}
        for stop in stops:
            self.stops_by_name[stop.name] = stop
            
        self.vehicles_by_route = defaultdict(list)
        for vehicle in vehicles:
            self.vehicles_by_route[vehicle.route_id].append(vehicle)
            
    def update_vehicles(self, vehicles):
        self.vehicles = vehicles
        self.vehicles_by_route = defaultdict(list)
        for vehicle in vehicles:
            self.vehicles_by_route[vehicle.route_id].append(vehicle)
        
    def find_stop(self,name):
        if name not in self.stops_by_name:
            raise InvalidStopError(f"Unknown stop: {name}")
        return self.stops_by_name[name]
    
    def routes_without_live_vehicles(self, station_name):
        target = self.find_stop(station_name)
        results = []

        for route in self.routes:
            station_index = index_of_station(route, target)

            if station_index is None:
                continue

            if not self.vehicles_by_route[route.route_id]:
                results.append(route)

        return results
    
    def incoming_vehicles(self,stop_name):
        target = self.find_stop(stop_name)
        results = []
        for route in self.routes:
            station_index = index_of_station(route, target)
            if station_index is None:
                continue
            for vehicle in self.vehicles_by_route[route.route_id]:
                here = nearest_stop_index(route, vehicle.lat, vehicle.long)
                away = station_index - here
                if away >= 0:
                    results.append((vehicle, route, away))
        results.sort(key=lambda item: item[2])   # closest first
        return results
    
    def vehicles_per_route(self):
        counts = Counter()
        for vehicle in self.vehicles:
            counts[vehicle.route_id] += 1
        return counts
        