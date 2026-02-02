from __future__ import annotations

from dataclasses import dataclass
from typing import List

from src.components import Direction, Map


@dataclass(init=False, repr=False, eq=False, frozen=True)
class Validator:
    map: Map

    def __init__(self, m: Map):
        object.__setattr__(self, "map", m.copy())

    def validate_solution(self, solution: List[Direction]) -> bool:
        """
        Validates a solution by applying the sequence of directions to the map and checking if the game is over.

        :param self: The validator instance
        :param solution: A list of Direction instances representing the solution to validate.
        :type solution: List[Direction]
        :return: True if the solution leads to the goal score, False otherwise.
        :rtype: bool
        """
        if not solution:
            return False

        for direction in solution:
            if not self.map.apply_operator(direction):
                return False

        return self.map.game_over()
