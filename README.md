Overview:
This Project is a Calgary transit tracker. It tracks BRT(MAX) busses and C-trains using live data from the City of Calgary / Calgary Transit's Live GTFS Feed

1. Uses
The transit tracker requires you provide a location, this location must be a Station/Stop name from the stop_names column of GTFS/stops.txt the program currently only accepts stops names in this format but we plan to expand it to cover coordinates and pottentially even adresses using the googlemaps API

2. Results 
If the program recognizes an accepted name it will list all incomming vehicle and how many stops away they are currently the program has no way of diferentiating incoming and outgoing vehicles (This is a limitation of the program) and the logic is instead based around the distance of a vehicle from the inputed stop. In further itterations we would add a headway attribute and only lookup vehicles with a headway directed to the requested stop

3. Next Steps 