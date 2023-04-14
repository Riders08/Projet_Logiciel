from typing import Optional

from tkinter import filedialog

from models.points import  FileRepo

class Controller:
    def __init__(self, video, view):
        self.video = video
        self.view = view
        self.points = FileRepo

    def open_file_explorer(self) -> Optional[str]:
        file_path = filedialog.askopenfilename(
            initialdir="./",
            title="Sélectionnez une vidéo",
            filetypes=(("Vidéos", "*.mov, *.mp4"),))
        return file_path or None
    
    def save_file(self) -> None:
        file_path = filedialog.asksaveasfile(
            initialdir="./",
            title="Sauvegarder un fichier",
            filetypes=(("Fichier CSV", "*.csv"),)
            )
        if file_path != "":
            self.points.save_file(file_path)

  
