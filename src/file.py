from pathlib import Path


#Class File will handle file operations such as reading
#get what kind of file it is, see if it exists, and get its father directory.
class File:
    def __init__(self,direction: str):
        self.path=Path(direction)

        if not self.path.exists():
            raise FileNotFoundError("El archivo no existe")

        if not self.path.is_file():
            raise ValueError("La ruta no corresponde a un archivo")

        self.name=self.get_name()
        self.type=self.get_suffix()
        self.weight=self.size()
        self.lastUpdate=self.get_last_update()
        self.creationTime=self.get_birth_date()

    def get_name(self):
        return self.path.name

    def get_suffix(self):
        return self.path.suffix

    def size(self):
        return self.path.stat().st_size
    def get_last_update(self):
        return self.path.stat().st_mtime
    def get_birth_date(self):
        return getattr(self.path.stat(),"str_birthtime",None)