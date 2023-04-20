from app.models import Point, FileRepo

from csv import reader
from random import randint
from typing import List
import os
import unittest


class TestFileRepo(unittest.TestCase):
    @staticmethod
    def random_points(n: int) -> List[Point]:
        arr = []
        for i in range(n):
            arr.append(Point(i, randint(0, 100), randint(0, 100)))
        return arr


    def test_file_repo(self):
        file_repo = FileRepo()
        rand_points = self.random_points(100)

        for p in rand_points:
            file_repo.add_point(p.frame_id, p.x, p.y)
        file_repo.save_file("test.csv")

        with open("test.csv") as f:
            file = reader(f, delimiter=',')

            for i, row in enumerate(file):
                if i == 0:
                    assert list(row) == ["Id", "x", "y"]
                    continue
                p = rand_points[i - 1]
                assert list(row) == [str(p.frame_id), str(p.x), str(p.y)]
        os.remove("test.csv")
