from TransitNetwork import TransitNetwork
from static_stops_parsing import CTRAIN_list,BRT_list,all_stops
from live_feed import get_vehicles
from exceptions import InvalidStopError
from console_displayable import show_results

routes = CTRAIN_list+BRT_list #concatenates BRT and C-train lists
stops = list(all_stops.values())
vehicles = get_vehicles() # calls get vehicle function

network = TransitNetwork(routes,stops,vehicles) # initialize the Transit Network Class!!!

def refresh(): #refresh function refreshes feed
    network.update_vehicles(get_vehicles())
    print("(feed refreshed)")


def main():

    print(f"Welcome to the Calgary Transit BRT/Ctrain Tracker\n\nThere are currently {len(vehicles)} vehicles being tracked\n")
    
    run = True # run controler
    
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