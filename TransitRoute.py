from abc import abstractmethod,ABC
from dataclasses import dataclass

#Data class Stop
@dataclass
class Stop:
    stop_id: str
    name: str
    lat: float
    lon: float

#Abstract Class TransitRoute Not directly insatiable but will be the template for BusRoute and TrainRoute
class TransitRoute(ABC):

    def __init__(self, route_id: str, name: str, stops: list[Stop] | None = None) -> None:
        self.route_id = route_id
        self.name = name
        self.stops = stops if stops is not None else []
        
    @abstractmethod
    def typical_headway(self):
        pass
    
    @abstractmethod
    def describe(self):
        pass

class BusRoute(TransitRoute):
    def __init__(self,route_id,name,stops):
        super().__init__(route_id,name,stops)
        
    def typical_headway(self):
        return "1min"
    def describe(self):
        return f"({self.route_id},{self.name},{self.stops})"
        
class TrainRoute(TransitRoute):
    def __init__(self,route_id,name,stops):
        super().__init__(route_id,name,stops)
    def typical_headway(self):
        return "1min"
    def describe(self):
        return f"({self.route_id},{self.name},{self.stops})"
    
@dataclass
class Vehicle:
    trip_id: str
    vehicle_id: str
    name: str
    lat: float
    long: float
    next_stop: str
    route_id: str