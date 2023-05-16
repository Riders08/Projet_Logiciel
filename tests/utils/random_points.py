from random import randint
from typing import List

from app.models import Point


def get_random_point(point_id: int = None) -> Point:
    return Point(point_id or randint(0, 100), randint(0, 100), randint(0, 100))


def get_random_points_list(n: int) -> List[Point]:
    arr = []
    i = 0
    for _ in range(n):
        i += randint(1, 10)
        point = get_random_point(i)
        arr.append(point)
    return arr
