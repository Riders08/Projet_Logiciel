from typing import Optional, Union

from numpy import ndarray
from PIL.Image import fromarray
from PIL.ImageTk import PhotoImage
from tkinter import messagebox, Canvas, NW, Tk
from cv2 import (
    VideoCapture, CAP_PROP_FRAME_WIDTH, CAP_PROP_FRAME_HEIGHT, COLOR_BGR2RGB,
    cvtColor
)


class Application:
    def __init__(self, window, window_title):
        self.pause = True
        self.filename: str = ""
        self.cap: Optional[VideoCapture] = None
        self.height: int = 0
        self.width: int = 0
        self.window = window
        self.canvas = Canvas(window)
        self.delay = 15   # ms
        self.filename = "./assets/videos/compteur.mp4"
        self.photo: Optional[PhotoImage] = None

        self.window.title(window_title)
        self.canvas.pack()
        self.open_file()
        self.play_video()
        self.window.mainloop()

    def open_file(self) -> None:
        self.pause = False
        self.cap = VideoCapture(self.filename)
        self.width = self.cap.get(CAP_PROP_FRAME_WIDTH)
        self.height = self.cap.get(CAP_PROP_FRAME_HEIGHT)
        self.canvas.config(width=self.width, height=self.height)

    def get_frame(self) -> Union[bool, Optional[ndarray]]:
        """
        Get only one frame.
        """
        if self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                self.pause = True
                messagebox.showerror(title='Alert', message='End of the video.')
                return ret, None
            return ret, cvtColor(frame, COLOR_BGR2RGB)

    def play_video(self) -> None:
        """
        Get a frame from the video source, and go to the next frame
        automatically.
        """
        ret, frame = self.get_frame()
        if ret:
            self.photo = PhotoImage(image=fromarray(frame))
            self.canvas.create_image(0, 0, image=self.photo, anchor=NW)
        if not self.pause:
            self.window.after(self.delay, self.play_video)

    def __del__(self) -> None:
        """
        Release the video source when the object is destroyed.
        """
        if self.cap.isOpened():
            self.cap.release()


# Create a window and pass it to videoGUI Class
Application(Tk(), "Video Tracker")
