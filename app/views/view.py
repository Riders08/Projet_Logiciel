import tkinter as tk
from tkinter import ttk
import PIL.Image
import PIL.ImageTk


class View(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.controller = None

    def set_controller(self, controller):
        self.controller = controller
