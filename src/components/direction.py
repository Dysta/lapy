from __future__ import annotations

from enum import Enum, auto
from typing import List


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()
    UNDEFINED = auto()

    def next_position(self, position: int, size: int) -> int:
        """
        Returns the next position index based on the current direction and the map size.

        :param self: The direction
        :param position: The current position of the player
        :type position: int
        :param size: The current map size
        :type size: int
        :return: The next position based on the current direction and the map size
        :rtype: int
        """
        # fmt: off
        next_pos = position + (size * 2 if self == Direction.DOWN else
                               -size * 2 if self == Direction.UP else
                               2 if self == Direction.RIGHT else
                               -2 if self == Direction.LEFT else 0)
        # fmt: on

        return next_pos

    def next_operator(self, position: int, size: int) -> int:
        """
        Returns the operator next to the position based on the current direction and the map size.

        :param self: The direction
        :param position: The current position of the player
        :type position: int
        :param size: The current map size
        :type size: int
        :return: The next operator position based on the current direction and the map size
        :rtype: int
        """
        # fmt: off
        next_ope = position + (size if self == Direction.DOWN else
                               -size if self == Direction.UP else
                               1 if self == Direction.RIGHT else
                               -1 if self == Direction.LEFT else 0)
        # fmt: on

        return next_ope

    def is_inside(self, position: int, size: int) -> bool:
        """Return weither or not the current direction is inside the map or not

        :param position: The current position of the player
        :type position: int
        :param size: The current map size
        :type size: int
        :return: True if the direction applied to the current position stay inside the map, False otherwise
        :rtype: bool
        """
        # fmt: off
        is_inside = (position + size < size * size if self == Direction.DOWN else
                     position - size > 0 if self == Direction.UP else
                     position + 1 < size if self == Direction.RIGHT else
                     position % size > 0 if self == Direction.LEFT else False)
        # fmt: on

        return is_inside

    def invert(self) -> Direction:
        """return the opposite direction

        :return: The opposite direction, left <-> right, up <-> down
        :rtype: Direction
        """
        d_map = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT,
        }

        return d_map.get(self, Direction.UNDEFINED)

    @classmethod
    def clean_path(cls, path: List[Direction]) -> List[Direction]:
        """Clean the current path by removing all the opposite move like Direction.LEFT following by Direction.RIGHT and Direction.LEFT

        :param path: The solution path
        :type path: List[Direction]
        :return: A solution path without parasite movements
        :rtype: List[Direction]
        """

        def _clean(sl: List[Direction]) -> List[Direction]:
            if len(sl) != 3:
                return sl

            a, b, c = sl[0], sl[1], sl[2]
            if a == c and a.invert() == b:
                return [a]
            return sl

        cleaned = [d for i in range(0, len(path) - 2, 3) for d in _clean(path[i : i + 3])]
        reste = len(path) - len(path) % 3
        return cleaned + path[reste:]

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Direction.{self.name}"
