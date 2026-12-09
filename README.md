Overview:

This Project is a Calgary transit tracker. It tracks BRT(MAX) busses and C-trains using live data from the City of Calgary / Calgary Transit's Live GTFS Feed

Instalation:
1. Download/Clone the Repository 
2. Install Dependancies from requirements.txt
3. Run main.py and interact with the program in the console

Running the Program:

1. Uses
The transit tracker requires you provide a location, this location must be a Station/Stop name from the stop_names column of GTFS/stops.txt the program currently only accepts stops names in this format but we plan to expand it to cover coordinates and pottentially adresses using the googlemaps API

2. Results 
If the program recognizes an accepted name it will list all incomming vehicles and how many stops away they are currently the program has no way of diferentiating incoming and outgoing vehicles (This is a limitation of the program) and the logic is instead based around the distance of a vehicle from the inputed stop. In further itterations we would add a headway attribute and only lookup vehicles with a headway directed to the requested stop

3. Next Steps/Limitations

    All 339 live vehicle trip IDs successfully matched the static GTFS dataset. However, after extended testing we realized none corresponded to C-Train routes. C-Train routes are supported using static data but can only be displayed live when they are available through Calgary Transit's Vehicle Positions feed. 

    We currently use one ordered trip per route rather than individual trips for each vehicle, which impacts vehicle direction and stop sequence readings


Structure:
main.py	- Imports nececary logic/modules and handles input
TransitRoute.py	- Defines TransitRoute (Abstract Class) and subclasses, and the Stop and Vehicle dataclasses
TransitNetwork.py - Manages routes, stops and vehicles and performs station searches
opener.py - Contains Opener class that reads static data files
static_trips_routes_parsing.py - Identifies tracked routes and their associated trip IDs
static_stops_parsing.py - Loads/parses stop information data from stops.txt
live_feed.py - downloads, parses and saves live vehicle data
vehicle_distance_logic.py - finds nearest stop and distance calculations
exceptions.py - Definition of exception for invalid stop names and Invalid Feed
protocols.py - Defines the Displayable Protocol
console_view.py	- handles format and displaying station search results
requirements.txt -list of project dependencies
eta.py	Contains earlier experimental ETA code that is not used by the current application

Team Contributions

- Sam:  [eta.py] code, responsible for developing the automated pytest suite.
- Zyad: [main.py,TransitRoute.py,TransitNetwork.py,opener.py,static_trips_routes_parsing.py,static_stops_parsing.py,live_feed.py,vehicle_distance_logic.py,exceptions.py,protocols.py,console_view.py] code. Static and live GTFS parsing, route and vehicle input validation, transit network, station search and distance logic, integration of the live feed, console interface, comments and documentation, Conceptual Design, Class Structure Desgin.

AI Disclosure:
Claude Sonnet, and Google Gemeni(The Google Search AI Overview) were used as learning tools throughout this project. They where used to troubleshoot errors with code and with Git, investigate the source of bugs and persistent errors as well as investigate the source of preformance bottlenecks in the code during development, All AI suggestions were thouroughly vetted and the code that is present is both understood and can be explained by group members.

Data Source: 
https://data.calgary.ca/Transportation-Transit/Calgary-Transit-Realtime-Service-Alerts-GTFS-RT/jhgn-ynqj/about_data
