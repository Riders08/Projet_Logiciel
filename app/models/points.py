import csv
from typing import List, Optional
from typing_extensions import Final


class Point:
    def __init__(self, frame_id: int, x: int, y: int):
        self.frame_id: Final[int] = frame_id
        self.x = x
        self.y = y

    def get_x(self) -> int:
        return self.x

    def get_y(self) -> int:
        return self.y

    def get_id(self) -> int:
        return self.frame_id

    def set_x(self, x: int) -> None:
        self.x = x

    def set_y(self, y: int) -> None:
        self.y = y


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
