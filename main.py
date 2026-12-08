from TransitNetwork import TransitNetwork
from static_stops_parsing import CTRAIN_list,BRT_list,all_stops
from live_feed import get_vehicles
from exceptions import InvalidStopError
from console_displayable import show_results

routes = CTRAIN_list+BRT_list
stops = list(all_stops.values())
vehicles = get_vehicles()

network = TransitNetwork(routes,stops,vehicles)

def refresh():
    network.update_vehicles(get_vehicles())
    print("(feed refreshed)")

    for route in network.routes:
        count = len(network.vehicles_by_route[route.route_id])
        print(f"{route.name}: {count} vehicles")


def main():

    print(f"Welcome to the Calgary Transit BRT/Ctrain Tracker\n\nThere are currently {len(vehicles)} vehicles being tracked\n")
    
    run = True
    
    while run:

        name = input("Station name (r to refresh, q to quit): ")

        if name == "q":
            run = False

        elif name == "r":
            refresh()
            
        else:
            try:
                results = network.incoming_vehicles(name)
                missing_routes = network.routes_without_live_vehicles(name)
                
                show_results(results,missing_routes)
                
                refresh()
                
            except InvalidStopError as err:
                print(err)
                refresh()
                
main()