import unittest

from app.models import Point


class TestPoint(unittest.TestCase):
    def test_points_getters(self):
        p = Point(1, 100, 50)
        assert p.get_id() == 1
        assert p.get_x() == 100
        assert p.get_y() == 50

    def test_points_setters(self):
        p = Point(1, 100, 50)
        p.set_x(2)
        p.set_y(3)
        assert p.get_x() == 2
        assert p.get_y() == 3
