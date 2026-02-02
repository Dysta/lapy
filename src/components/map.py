from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
from typing import List, TypeAlias, Union

from .direction import Direction
from .operator import Operator

Case: TypeAlias = Union[int, Operator]


@dataclass(eq=False, order=False, init=False)
class Map:
    level: int
    size: int
    goal_score: int
    starting_score: int
    position: int
    grid: List[Case]

    class MapLineConstants(IntEnum):
        LEVEL = 0
        SIZE = 1
        INT_CONTENT = 2
        OPS_CONTENT = 3
        START_POS = 4
        GOAL_SCORE = 5

    def __init__(
        self,
        level: int,
        size: int,
        goal_score: int,
        position: int,
        grid: List[Case],
    ):
        self.level = level
        self.size = size
        self.goal_score = goal_score
        self.position = position
        self.grid = grid

        self.starting_score = int(self.grid[self.position])

    def game_over(self) -> bool:
        """
        Checks if the game is over, which occurs when the actual score matches the goal score.

        :return: True if the game is over, False otherwise.
        """
        return self.actual_score == self.goal_score

    def get_operator(self, dir: Direction) -> Operator:
        """
        Returns the operator at the current position in the specified direction.

        :param dir: The direction to check for the operator.
        :return: The operator at the current position in the specified direction.
        """
        inside = dir.is_inside(self.position, self.size)
        if not inside:
            return Operator.UNDEFINED

        next_operator = dir.next_operator(self.position, self.size)
        return self.grid[next_operator]

    def apply_operator(self, dir: Direction) -> bool:
        """
        Applies the operator in the specified direction to the current score. When a operator is applied, the new operator is the inverse of the previous one. For example, if the operator is PLUS, the next operator will be MINUS.

        :param dir: The direction in which to apply the operator.
        :return: True if the operator was successfully applied, False otherwise.
        """
        operator = self.get_operator(dir)
        if operator == Operator.UNDEFINED:
            return False

        next_position = dir.next_position(self.position, self.size)
        next_operator = dir.next_operator(self.position, self.size)

        if operator == Operator.DIVIDE and self.actual_score % int(self.grid[next_position]) != 0:
            return False

        old_value = self.grid[next_position]
        self.grid[next_operator] = self.grid[next_operator].invert()
        self.grid[next_position] = operator.apply(
            self.actual_score, self.grid[next_position])
        self.grid[self.position] = old_value

        self.position = next_position
        return True

    def copy(self) -> Map:
        """
        Creates a copy of the current Map instance.

        :return: A new Map instance with the same attributes.
        """
        return Map(
            level=self.level,
            size=self.size,
            goal_score=self.goal_score,
            position=self.position,
            grid=self.grid.copy(),
        )

    @classmethod
    def from_file(cls, file_path: str) -> Map:
        """
        Loads a LabyMap from a file containing information on successive lines.

        The file should contain:
        1. The level name.
        2. The size of the map.
        3. The content of the cells of the map from top-left to bottom-right,
        as a list of integers separated by spaces.
        4. The content of the cells of the map from top-left to bottom-right,
        as a list of characters.
        5. The start position, given as an index in the content list (not coordinates).
        6. The goal score.

        Note: The starting position also defines the starting score.

        :param filename: Path to the file to read information from.
        :return: A LabyMap instance, or raise ValueError if the file format is incorrect.
        :raises ValueError: If the file does not contain the expected number of lines or if the content is invalid.
        :raises FileNotFoundError: If the file does not exist.
        """
        with open(file_path, "r") as file:
            lines = file.readlines()

        if len(lines) != 6:
            raise ValueError("File must contain 6 lines of data.")

        level = int(lines[Map.MapLineConstants.LEVEL].strip())
        size = int(lines[Map.MapLineConstants.SIZE].strip())
        if size % 2 == 0:
            raise ValueError("Size must be an odd number.")

        grid_numbers = iter(
            lines[Map.MapLineConstants.INT_CONTENT].strip().split())
        grid_operators = iter(lines[Map.MapLineConstants.OPS_CONTENT].strip())

        position = int(lines[Map.MapLineConstants.START_POS].strip())
        goal_score = int(lines[Map.MapLineConstants.GOAL_SCORE].strip())

        grid: List[Case] = [Operator.UNDEFINED] * (size * size)
        idx = 0
        while idx < size * size:
            if idx != 0 and idx % size - 1 == 0:
                idx += size - 1
            grid[idx] = int(next(grid_numbers, 0))
            idx += 2

        for i in range(1, size * size, 2):
            grid[i] = Operator(next(grid_operators))

        nb_int_per_row = (size + 1) // 2
        int_row = (position - 1) // nb_int_per_row
        int_col = (position - 1) % nb_int_per_row
        starting_index = int_row * 2 * size + int_col * 2

        return cls(
            level=level,
            size=size,
            goal_score=goal_score,
            position=starting_index,
            grid=grid,
        )

    @property
    def actual_score(self) -> int:
        """
        Returns the actual score based on the current position in the grid.
        The score is determined by the value at the current position in the grid.
        """
        return int(self.grid[self.position])

    def __str__(self) -> str:
        lines = []
        even_line = True

        for row in range(self.size):
            line = []
            for col in range(self.size):
                i = row * self.size + col
                cell = self.grid[i]

                if even_line:
                    if i % 2 == 0:
                        width = 1 if cell > 9 else 2  # type: ignore
                        text = f"\033[7m{cell}\033[0m{'':<{width}}" if i == self.position else f"{cell:<3}"
                    else:
                        text = f"{cell:<3}"  # type: ignore
                else:
                    text = f"{cell:<3}"  # type: ignore

                line.append(text)

            lines.append("".join(line))
            even_line = not even_line

        head = f"Level {self.level} : {self.starting_score} -> {self.goal_score} : {self.actual_score}\n"
        return head + "\n".join(lines)

    def __repr__(self) -> str:
        return (
            f"Map(level={self.level}, size={self.size}, "
            f"goal_score={self.goal_score}, starting_score={self.starting_score}, "
            f"position={self.position}, grid={self.grid})"
        )
