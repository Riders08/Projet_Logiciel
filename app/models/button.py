from tkinter import LEFT, Button as tkButton


class Button(tkButton):
    def __init__(self, frame, text, color, command):
        super().__init__(
            frame,
            text=text,
            disabledforeground=color,
            activebackground=color,
            command=command,
        )
        self.pack(side=LEFT)
