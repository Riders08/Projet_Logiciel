import csv
from typing import List, Optional

from .point import Point


class FileRepo:
    """A file repository for points."""

    def __init__(self):
        self.__point_list: List[Point] = []

    def get_point(self, frame_id: int) -> Optional[Point]:
        """Get a point by frame id.

        Args:
            frame_id (int): The frame id of the point

        Returns:
            The point with the given frame id, or None if not found
        """
        for point in self.__point_list:
            if point.get_id() == frame_id:
                return point
        return None

    def add_point(self, frame_id: int, x: int, y: int) -> None:
        """Add a point to the repository.

        If the point already exists, update its coordinates

        Args:
            frame_id (int): The frame id of the point
            x (int): The x coordinate of the point
            y (int): The y coordinate of the point
        """
        point = self.get_point(frame_id)
        if point is None:
            self.__point_list.append(Point(frame_id, x, y))
            return
        point.set_x(x)
        point.set_y(y)

    def save_file(self, path: str) -> None:
        """Save the points to a csv file.

        Args:
            path (str): The path to the csv file
        """
        with open(path, "w", newline="") as f:
            file = csv.writer(f)
            file.writerow(["Id", "x", "y"])
            for p in self.__point_list:
                file.writerow([p.get_id(), p.get_x(), p.get_y()])
