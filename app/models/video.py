from typing import Optional, List

from numpy import ndarray
from tkinter import messagebox
from cv2 import (
    VideoCapture,
    CAP_PROP_FRAME_WIDTH,
    CAP_PROP_FRAME_HEIGHT,
    COLOR_BGR2RGB,
    cvtColor,
    resize,
)


class Video:
    """The video model.

    Store the video as a list of frames, the height and width of the video, and
    the current frame id. The frame id is used to get the next or previous frame
    of the video.
    """

    def __init__(self):
        self.cap: Optional[VideoCapture] = None
        self.video: List[ndarray] = []
        self.height: int = 0
        self.width: int = 0
        self.frame_id: int = 0

    def set_video(self, path: str) -> None:
        """Set the video to the given path.

        Args:
            path (str): The path to the video in the filesystem
        """
        self.cap = VideoCapture(path)
        self.width = self.cap.get(CAP_PROP_FRAME_WIDTH)
        self.height = self.cap.get(CAP_PROP_FRAME_HEIGHT)

        while True:
            if not self.cap.isOpened():
                return

            ret, frame = self.cap.read()
            if not ret:
                return

            self.video.append(cvtColor(frame, COLOR_BGR2RGB))

    def get_frame(self) -> Optional[ndarray]:
        """Get the next frame.

        Returns:
            The frame as a numpy.ndarray object, or None if the frame
            does not exist (for example if it's the end of the video).
        """
        if self.cap is None:
            return None

        if self.frame_id == len(self.video):
            messagebox.showerror(title="Alert", message="End of the video.")
            return None

        self.frame_id += 1
        frame = resize(self.video[self.frame_id - 1], (self.width, self.height))
        return frame

    def get_last_frame(self) -> Optional[ndarray]:
        """Get the last frame.

        Returns:
            The frame as a numpy.ndarray object, or None if the frame
            does not exist (for example if it's the start of the video).
        """
        if self.cap is None:
            return None

        if self.frame_id == 0:
            return None

        self.frame_id -= 1
        frame = resize(self.video[self.frame_id - 1], (self.width, self.height))
        return frame
