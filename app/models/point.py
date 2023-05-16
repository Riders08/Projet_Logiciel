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
