from TransitNetwork import TransitNetwork
from static_stops_parsing import CTRAIN_list,BRT_list,all_stops
from live_feed import get_vehicles
from exceptions import InvalidStopError
import time

routes = CTRAIN_list+BRT_list
stops = list(all_stops.values())
vehicles = get_vehicles()


network = TransitNetwork(routes,stops,vehicles)

def refresh():
    network.update_vehicles(get_vehicles())
    print("(feed refreshed)")
    

def main():
    
    run = True
    first_run = True
    
    while run:
        if first_run:
            print(f"Welcome to the Calgary Transit BRT/Ctrain Tracker\n\nThere are currently {len(vehicles)} vehicles being tracked\n")
        
        name = input("Station name (r to refresh, q to quit): ")

        if name == "q":
            run = False

        elif name == "r":
            refresh()
            
        else:
            try:
                results = network.incoming_vehicles(name)
                first_run = False
                if not results:
                    print("No approaching vehicles found for that stop.")
                    
                for vehicle, route, away in results:
                    print(f"{route.name}: vehicle {vehicle.vehicle_id} is {away} stops away")
                
                refresh()
                
            except InvalidStopError as err:
                print(InvalidStopError(f"Unknown Stop: '{name}'"))
                first_run = False
                refresh()
        
#main()