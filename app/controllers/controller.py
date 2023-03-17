from typing import Optional

from tkinter import filedialog


class Controller:
    def __init__(self, video, view):
        self.video = video
        self.view = view

    def open_file_explorer(self) -> Optional[str]:
        file_path = filedialog.askopenfilename(
            initialdir="./",
            title="Sélectionnez une vidéo",
            filetypes=(("Vidéos", "*.mov, *.mp4"),))
        return file_path or None
