from folder import Folder
from file import File
from pathlib import Path
import inspect 
import shutil
def files_per_directory(folder : Folder,level: int = 0):
    print(" " * level + "|_" + folder.name)

    for file_temp in folder.content:
        if isinstance(file_temp, Folder):
            files_per_directory(file_temp, level + 1)
        else:
            print(" " * (level + 1) + "|_" + file_temp.name)

     
def move_file(file: File, direction: str):
    shutil.move(file.path,direction)

def move_folder(folder: Folder,direction:str):
    shutil.move(folder.path,direction)