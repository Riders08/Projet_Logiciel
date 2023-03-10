from tkinter import Frame


class View(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.controller = None

    def set_controller(self, controller):
        self.controller = controller
