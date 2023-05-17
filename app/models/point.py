from typing_extensions import Final


class Point:
    """A point in a frame.

    Store the frame id and the coordinates of a point in a frame

    Args:
        frame_id (int): The frame id of the point
        x (int): The x coordinate of the point
        y (int): The y coordinate of the point
    """

    def __init__(self, frame_id: int, x: int, y: int):
        self.frame_id: Final[int] = frame_id
        self.__x = x
        self.__y = y

    def get_x(self) -> int:
        """Get the x coordinate of the point."""
        return self.__x

    def get_y(self) -> int:
        """Get the y coordinate of the point."""
        return self.__y

    def get_id(self) -> int:
        """Get the frame id of the point."""
        return self.frame_id

    def set_x(self, x: int) -> None:
        """Set the x coordinate of the point."""
        self.__x = x

    def set_y(self, y: int) -> None:
        """Set the y coordinate of the point."""
        self.__y = y
