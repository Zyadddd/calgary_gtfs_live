class Opener:
    
    def __init__(self,file_name):
        self.file_name = "GTFS/"+file_name
        self.content = None
        self.rows = None
        self.n_cells = None
        
    def open_file(self):
        with open(self.file_name, "r", encoding="utf-8") as file:
            self.content = file.read()
            self.rows = self.content.split(sep="\n")
            self.n_cells = len(self.rows[0].split(sep=","))     