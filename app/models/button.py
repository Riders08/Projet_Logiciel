from tkinter import LEFT, Button as tkButton


class Button(tkButton):
    def __init__(self, frame, text, command):
        super().__init__(frame, text=text, command=command)
        self.pack(side=LEFT)
