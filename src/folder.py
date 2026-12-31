from  file import File
from pathlib import Path


class Folder:
    def __init__(self,direction):
        self.path=Path(direction)
        if not self.path.exists():
            raise FileNotFoundError("El folder no existe")
        
        if not self.path.is_dir():
            raise ValueError("La ruta es un archivo exacto")
        self.name=self.get_name()
        self.files=self.extract_files()

    def get_name(self):
        return self.path.name
    def extract_files(self):
        temp=[]
        for entry in self.path.iterdir():
            if entry.is_file():
                f=File(entry)
                temp.append(f)    
            
        return temp
