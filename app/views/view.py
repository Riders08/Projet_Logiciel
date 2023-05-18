from PIL.ImageTk import PhotoImage
from tkinter import Canvas, Frame, Menu

from typing import Optional

from app.models import Button


class View(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.controller = None
        self.parent = parent

        self.canvas = Canvas(self.parent)
        self.delay = 15  # ms
        self.filename = "./assets/videos/compteur.mp4"
        self.photo: Optional[PhotoImage] = None
        self.couleur="dodgerblue"
        self.canvas.pack()

    def set_controller(self, controller):
        self.controller = controller
        self.__set_menuBar()

    def __set_menuBar(self):
        menubar = Menu(self.parent)
        file_button = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_button)
        file_button.add_command(
            label="Open", command=self.controller.open_file_explorer
        )
        file_button.add_command(label="Export", command=self.controller.save_file)
        self.parent.config(menu=menubar)

    def set_size(self, width: int, height: int):
        self.canvas.config(width=width, height=height)

        def add_buttons(self, forward_func, play_func, last_func) -> None:
        button_frame = Frame(self.parent)
        button_frame.place(x=465, y=650)

        last_button = Button(button_frame, text="Back",disabledforeground=self.couleur,activebackground= self.couleur,command=last_func)
        last_button.pack(side=LEFT)

        play_button = Button(button_frame, text="Play/Pause",disabledforeground=self.couleur, activebackground=self.couleur ,command=play_func)   
        play_button.pack(side=LEFT)
        

        forward_button = Button(button_frame, text="Next",disabledforeground=self.couleur,activebackground= self.couleur,command=forward_func)
        forward_button.pack(side=LEFT)

    @staticmethod
    def set_button_text(btn: Button, newtext: str):
        btn.config(text=newtext)