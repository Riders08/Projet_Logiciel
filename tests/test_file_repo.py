from csv import reader
from random import randint
from typing import List
import os
import unittest

from app.models import Point, FileRepo


class TestFileRepo(unittest.TestCase):
    @staticmethod
    def random_points(n: int) -> List[Point]:
        arr = []
        i = 0
        for _ in range(n):
            i += randint(1, 10)
            arr.append(Point(i, randint(0, 100), randint(0, 100)))
        return arr

    def test_file_repo(self):
        file_repo = FileRepo()
        rand_points = self.random_points(100)

        for p in rand_points:
            file_repo.add_point(p.frame_id, p.x, p.y)
        file_repo.save_file("test.csv")

        file_result = []
        with open("test.csv") as f:
            file = reader(f, delimiter=",")
            for i, point in enumerate(file):
                file_result.append(point)

        assert file_result[0] == ["Id", "x", "y"]

        for i, point in enumerate(rand_points):
            file_row = file_result[i + 1]
            assert file_row == [str(point.frame_id), str(point.x), str(point.y)]
        os.remove("test.csv")
