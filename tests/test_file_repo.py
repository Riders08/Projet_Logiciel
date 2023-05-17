from csv import reader
import os
import unittest

from app.models import Point, FileRepo
from tests.utils import get_random_points_list


class TestFileRepo(unittest.TestCase):
    def test_add_point(self):
        file_repo = FileRepo()
        rand_points = get_random_points_list(100)

        for p in rand_points:
            file_repo.add_point(p.get_id(), p.get_x(), p.get_y())

        for actual_point in rand_points:
            point = file_repo.get_point(actual_point.get_id())
            assert isinstance(point, Point)
            assert actual_point.get_id() == point.get_id()
            assert actual_point.get_x() == point.get_x()
            assert actual_point.get_y() == point.get_y()

    def test_save_csv(self):
        file_repo = FileRepo()
        rand_points = get_random_points_list(100)

        for p in rand_points:
            file_repo.add_point(p.get_id(), p.get_x(), p.get_y())
        file_repo.save_file("test.csv")

        file_result = []
        with open("test.csv") as f:
            file = reader(f, delimiter=",")
            for i, point in enumerate(file):
                file_result.append(point)

        assert file_result[0] == ["Id", "x", "y"]

        for i, point in enumerate(rand_points):
            file_row = file_result[i + 1]
            assert file_row == [
                str(point.get_id()),
                str(point.get_x()),
                str(point.get_y()),
            ]
        os.remove("test.csv")
