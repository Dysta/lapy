from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

from src.components import Direction, Map


@dataclass(init=False, repr=False, eq=False, frozen=True)
class BaseSolver(ABC):
    map: Map
    _check_map: Map

    def __init__(self, m: Map):
        object.__setattr__(self, "map", m.copy())
        object.__setattr__(self, "_check_map", m.copy())

    @abstractmethod
    def solve(self, *args, **kwargs) -> List[Direction]:
        """
        Abstract method to solve a map. It must return a list of Direction to solve the map.
        This method should be implemented by subclasses.

        :param self: The solver instance
        :param args: Additional arguments to give to the solver (if any)
        :param kwargs: Additional keyword arguments to give to the solver (if any)
        :return: A list of Direction instances representing the solution.
        :rtype: List[Direction]
        """
        raise NotImplementedError("This method should be overridden by subclasses.")

    def validate_solution(self, solution: List[Direction]) -> bool:
        """
        Validates a solution by applying the sequence of directions to the map and checking if the game is over.

        :param self: The solver instance
        :param m: The map to validate the solution against.
        :type m: Map
        :param solution: A list of Direction instances representing the solution to validate.
        :type solution: List[Direction]
        :return: True if the solution leads to the goal score, False otherwise.
        :rtype: bool
        """
        for direction in solution:
            if not self._check_map.apply_operator(direction):
                return False

        return self._check_map.game_over()
