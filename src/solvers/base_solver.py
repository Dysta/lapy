from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

from src.components import Direction, Map


@dataclass(init=False, repr=False, eq=False, frozen=True)
class BaseSolver(ABC):
    map: Map

    def __init__(self, m: Map):
        object.__setattr__(self, "map", m.copy())

    @abstractmethod
    def solve(self, *args, **kwargs) -> List[Direction]:
        """
        Abstract method to solve a map. It must return a list of Direction to solve the map.
        This method should be implemented by subclasses.
        """
        raise NotImplementedError(
            "This method should be overridden by subclasses.")
