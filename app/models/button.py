from tkinter import LEFT, Button as tkButton


class Button(tkButton):
    def __init__(self, frame, text,disabledforeground,activebackground, command):
        super().__init__(frame, text=text,disabledforeground=disabledforeground, activebackground=activebackground,command=command)
        self.pack(side=LEFT)
