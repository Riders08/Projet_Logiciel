import csv
from typing import Final, List


class Point:
    def __init__(self, frame_id: int, x: int, y: int):
        self.frame_id: Final[int] = frame_id
        self.x = x
        self.y = y


class FileRepo:
    def __init__(self):
        self.point_list: List[Point] = []

    def add_point(self, frame_id: int, x: int, y: int) -> None:
        self.point_list.append(Point(frame_id, x, y))

    def save_file(self, path: str) -> None:
        with open(path, "w", newline="") as f:
            file = csv.writer(f)
            file.writerow(["Id", "x", "y"])
            for p in self.point_list:
                file.writerow([p.frame_id, p.x, p.y])
