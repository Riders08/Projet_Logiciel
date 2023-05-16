import csv
from typing import List, Optional

from .point import Point


class FileRepo:
    def __init__(self):
        self.point_list: List[Point] = []

    def get_point(self, frame_id: int) -> Optional[Point]:
        for point in self.point_list:
            if point.get_id() == frame_id:
                return point
        return None

    def add_point(self, frame_id: int, x: int, y: int) -> None:
        frame = self.get_point(frame_id)
        if frame is None:
            self.point_list.append(Point(frame_id, x, y))
            return
        index = frame.get_id()
        self.point_list[index].set_x(x)
        self.point_list[index].set_y(y)

    def save_file(self, path: str) -> None:
        with open(path, "w", newline="") as f:
            file = csv.writer(f)
            file.writerow(["Id", "x", "y"])
            for p in self.point_list:
                file.writerow([p.get_id(), p.get_x(), p.get_y()])
