from __future__ import annotations

from enum import Enum, auto


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()
    UNDEFINED = auto()

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Direction.{self.name}"
