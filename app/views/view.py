from tkinter import Frame,Menu

from typing import Optional

from PIL.ImageTk import PhotoImage
from tkinter import Canvas, Button


class View(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.controller = None
        self.parent=parent
        
        self.canvas = Canvas(self.parent)
        self.delay = 15  # ms
        self.filename = "./assets/videos/compteur.mp4"
        self.photo: Optional[PhotoImage] = None

        self.canvas.pack()
        

    def set_controller(self, controller):
        self.controller = controller
        self.__set_menuBar()
    
    def __set_menuBar(self):
        menuBar=Menu(self.parent)
        menufile= Menu(menuBar, tearoff = 0)
        menuedit= Menu(menuBar, tearoff = 0)
        menuview= Menu(menuBar, tearoff = 0)
        menuBar.add_cascade(label='file',menu=menufile)
        menuBar.add_cascade(label='edit',menu=menuedit)
        menuBar.add_cascade(label='view',menu=menuview)
        menufile.add_command(label="open", command = self.controller.open_file_explorer)
        menufile.add_command(label="export", command = self.controller.save_file)
        self.parent.config(menu=menuBar)

    def set_size(self, width: int, height: int):
        self.canvas.config(width=width, height=height)
        
    def add_buttons(self, forward_func, play_func) -> None:
        button_frame = Frame(self.parent)
        button_frame.place(x = 540, y = 650)
        
        forward_button = Button(button_frame, text="Next frame", command=forward_func)
        forward_button.pack()

        play_button = Button(button_frame, text="Play / pause", command=play_func)
        play_button.pack()
        
