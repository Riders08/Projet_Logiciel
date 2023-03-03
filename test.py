from app import Point, FileRepo

from csv import reader
from random import randint
from typing import List
from os import remove


def random_points(n: int) -> List[Point]:
    arr = []
    for i in range(n):
        arr.append(Point(i, randint(0, 100), randint(0, 100)))
    return arr


def test_FileRepo():
    file_repo = FileRepo()
    rand_points = random_points(100)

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
    remove("test.csv")


if __name__ == "__main__":
    test_FileRepo()
