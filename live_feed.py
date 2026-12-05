import requests
from google.protobuf.message import DecodeError
from google.transit import gtfs_realtime_pb2
from TransitRoute import Vehicle
from static_trips_routes_parsing import trip_ids_by_route,BRT_list

FEED_URL = "https://data.calgary.ca/download/am7c-qe3u/application%2Foctet-stream"
SNAPSHOT = "vehiclepositions.pb"

# Code Pseudocode/Boilerplate from https://gtfs.org/documentation/realtime/language-bindings/python/ and https://protobuf.dev/reference/python/python-generated/

# 0. InvalidFeedError Exception 
class InvalidFeedError(Exception):
    """Raised when data is not a valid GTFS Realtime feed."""

# 1. Parse The GTFS Feed from binary to a FeedMessage, and catch any parsing exceptions that ParsefromString() might raise and raise it as a InvalidFeedError
def parse_feed(data: bytes) -> gtfs_realtime_pb2.FeedMessage:
    feed = gtfs_realtime_pb2.FeedMessage()
    try:
        feed.ParseFromString(data) 
    except DecodeError as e:
        raise InvalidFeedError("Data is not a valid GTFS Realtime feed") from e
    return feed

# 2. Send a HTTPS request to FEED_URL and run the parse_feed function on the response returns the feed in JSON format
def load_feed() -> gtfs_realtime_pb2.FeedMessage:
    try:
        response = requests.get(FEED_URL, timeout=30)
        response.raise_for_status() #Raises HTTPError if it occurs
        feed = parse_feed(response.content) # run parse_feed function on binary output of the HTTP request
        
        #(Offline Backup) writes the latest working request to the vehiclepositions.pb file incase requests stop returning
        with open(SNAPSHOT, "wb") as file: 
            file.write(response.content)
        
        #returns feed for later processing
        return feed
    # Incase of exception opens last saved request
    except (requests.RequestException, InvalidFeedError):
        # run parse_feed function on SNAPSHOT (vehiclepositions.pb)
        with open(SNAPSHOT, "rb") as file:
                return parse_feed(file.read())

# 3. Loads feed 
def vehicles_from_feed(feed: gtfs_realtime_pb2.FeedMessage) -> list[Vehicle]:
    vehicles = [] #vehicle list which will store Vehicle instances
    for entity in feed.entity: 
        if not entity.HasField("vehicle"):
            continue
        v = entity.vehicle
        vehicles.append(Vehicle(
            trip_id=v.trip.trip_id,
            vehicle_id=v.vehicle.id,
            name=v.vehicle.label,
            lat=v.position.latitude,
            long=v.position.longitude,
            next_stop=v.stop_id,
            route_id=v.trip.route_id,
        ))
    return vehicles


trip_to_route = {}
for route_id, trip_ids in trip_ids_by_route.items():
    for trip_id in trip_ids:
        trip_to_route[trip_id] = route_id 


def get_vehicles() -> list[Vehicle]:
    return vehicles_from_feed(load_feed())

if __name__ == "__main__":


    feed = load_feed()
    vehicles = get_vehicles()
    route_to_vehicles = {}
    
    for vehicle in vehicles:
        try:
            route_id = trip_to_route[vehicle.trip_id]
            for b in BRT_list:
                if route_id == b.route_id:
                    print(b.name)
        except KeyError:
            continue
        
    
    #print(feed.entity[0])          # every field the feed sets for one entity
    

    #print(trip_to_route[f"{vehicles[0].trip_id}"])