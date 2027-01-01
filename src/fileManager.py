from folder import Folder
from file import File
import shutil
def files_per_directory(folder : Folder):
    for file_temp in folder.files:
        print(file_temp.name)
     
def move_file(file: File, direction: str):
    shutil.move(file.path,direction)

def move_folder(folder: Folder,direction:str):
    shutil.move(folder.path,direction)