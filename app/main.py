from models import Video
from views import View
from controllers import Controller

import tkinter as tk


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Video Tracker')
        # create a video model
        video = Video()
        # create a view and place it on the root window
        view = View(self)
        # create a controller
        controller = Controller(video, view)
        # set the controller to view
        view.set_controller(controller)

    def mainloop(self) -> None:
        ...


if __name__ == '__main__':
    app = Application()
    app.mainloop()
