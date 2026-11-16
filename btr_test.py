from TransitRoute import BusRoute, Stop

class Opener:
    
    def __init__(self,file_name):
        self.file_name = file_name
        self.content = None
        self.rows = None
        self.n_cells = None
        
    def open_file(self):
        with open(self.file_name, "r", encoding="utf-8") as file:
            self.content = file.read()
            self.rows = self.content.split(sep="\n")
            self.n_cells = len(self.rows[0].split(sep=","))
                
            
routes = Opener("routes.txt")
routes.open_file()

BRT_list = []

for row in routes.rows[1:]:
    cell = row.split(sep=",")
    try:
        if "MAX" in cell[2]:
            BRT_list.append(BusRoute(cell[0],cell[2],[]))
    except IndexError:
        pass

trips = Opener("trips.txt")
trips.open_file()

for row in trips.rows[1:]:
    cell = row.split(sep=",")
    try:
        for b in range(len(BRT_list)):
            if cell[0] in BRT_list[b].route_id:
                BRT_list[b].stops = cell[6]
    except IndexError:
        pass          

shapes = Opener("shapes.txt")
shapes.open_file()

for row in trips.rows[1:]:
    cell = row.split(sep=",")
    try:
        for b in range(len(BRT_list)):
            if cell[0] in BRT_list[b].stops:
                BRT_list[b][2].stops = 
    except TypeError:
        pass          

           
for b in range(len(BRT_list)):
    print(BRT_list[b].describe())