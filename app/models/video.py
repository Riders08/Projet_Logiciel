from typing import Optional

from numpy import ndarray
from PIL.ImageTk import PhotoImage
from tkinter import messagebox, Canvas, NW
from cv2 import (
    VideoCapture, CAP_PROP_FRAME_WIDTH, CAP_PROP_FRAME_HEIGHT, COLOR_BGR2RGB,
    cvtColor, resize
)

class Video:
    def __init__(self):  
        self.pause = True
        self.cap: Optional[VideoCapture] = None
        self.height: int = 0
        self.width: int = 0

    def run_video(self, path: str):
        self.pause = False
        self.cap = VideoCapture(path)
        self.width = self.cap.get(CAP_PROP_FRAME_WIDTH)
        self.height = self.cap.get(CAP_PROP_FRAME_HEIGHT)

    def get_frame(self) -> Optional[ndarray]:
        """
        Get the next frame, if available, of self.cap.

        Returns:
            The frame as a numpy.ndarray object, or None if the frame
            does not exist (for example if it's the End of the video).
        """
        if not self.cap.isOpened():
            return None

        ret, frame = self.cap.read()
        if not ret:
            messagebox.showerror(title="Alert", message="End of the video.")
            return None

        self.pause = False
        frame = resize(frame, (self.width, self.height))
        return cvtColor(frame, COLOR_BGR2RGB)