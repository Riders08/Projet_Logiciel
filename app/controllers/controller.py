from typing import Optional

from PIL import Image
from PIL.ImageTk import PhotoImage
from tkinter import NW, filedialog, messagebox

from app.models import FileRepo, Video
from app.views import View


class Controller:
    def __init__(self, video: Video, view: View):
        self.pause = True
        self.video = video
        self.view = view
        self.points = FileRepo()
        self.file_path = ""

        self.delay = 15  # ms
        self.photo: Optional[PhotoImage] = None
        self.__tk_image: Optional[PhotoImage] = None

        self.last_placed_point_id: int = 0

    def open_file_explorer(self) -> None:
        file_path = filedialog.askopenfilename(
            initialdir="./",
            title="Sélectionnez une vidéo",
            filetypes=(("Vidéos", "*.mov, *.mp4"),),
        )
        if file_path == "":
            return
        self.file_path = file_path
        self.video.set_video(self.file_path)

        coef = 1080 / self.video.width
        if self.video.height * coef > 720:
            coef = 720 / self.video.height

        self.video.width = int(self.video.width * coef)
        self.video.height = int(self.video.height * coef)

        self.view.set_size(width=self.video.width, height=self.video.height)
        self.play_frame()
        self.view.add_buttons(
            self.play_frame, self.play_video_button, self.play_last_frame
        )

    def save_file(self) -> None:
        file_path = filedialog.asksaveasfile(
            initialdir="./",
            title="Sauvegarder un fichier",
            filetypes=(("Fichier CSV", "*.csv"),),
        )
        if file_path is None or file_path.name == "":
            messagebox.showerror(
                title="Alerte",
                message="Une erreur est survenue lors de la sauvegarde du fichier.",
            )
            return
        self.points.save_file(file_path.name)
        messagebox.showinfo(title="Title", message="Fichier sauvegardé avec succès.")

    def play_frame(self) -> bool:
        """
        Get a frame from the video source, and go to the next frame
        automatically.
        """
        return self.__display_frame(self.video.get_frame())

    def play_last_frame(self) -> bool:
        """
        Get a frame from the video source, and go to the next frame
        automatically.
        """
        return self.__display_frame(self.video.get_last_frame())

    def __display_frame(self, frame) -> bool:
        if frame is None:
            return False
        self.photo = Image.fromarray(frame)

        point = self.points.get_point(self.video.frame_id)
        image = self.photo
        if point is not None:
            point_image = Image.open("./assets/images/point.png")
            image.paste(
                point_image,
                (
                    point.get_x() - point_image.width // 2,
                    point.get_y() - point_image.height // 2,
                ),
                mask=point_image,
            )

        self.__tk_image = PhotoImage(image=image)
        self.view.canvas.create_image(0, 0, image=self.__tk_image, anchor=NW)
        self.view.canvas.bind("<Button-1>", self.add_point)
        return True

    def add_point(self, event) -> None:
        if self.last_placed_point_id == self.video.frame_id:
            return
        self.last_placed_point_id = self.video.frame_id
        self.points.add_point(self.video.frame_id, event.x, event.y)
        self.play_frame()

    def play_video_button(self) -> None:
        self.pause = not self.pause

        if not self.pause:
            self.run_video()

    def run_video(self) -> None:
        if self.pause:
            return

        success = self.play_frame()
        if not success:
            self.pause = True
            return
        self.view.parent.after(self.delay, self.run_video)
