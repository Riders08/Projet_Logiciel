from app.models import Video
from app.views import View
from app.controllers import Controller

from tkinter import Tk


class Application(Tk):
    def __init__(self):
        super().__init__()
        self.title("Video Tracker")
        self.geometry("1080x720")

        # create a video model
        video = Video()
        # create a view and place it on the root window
        view = View(self)
        # create a controller
        controller = Controller(video, view)
        # set the controller to view
        view.set_controller(controller)


if __name__ == "__main__":
    app = Application()
    app.mainloop()
