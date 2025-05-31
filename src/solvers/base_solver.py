from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from src.components import Direction, Map


class BaseSolver(ABC):
    @staticmethod
    @abstractmethod
    def solve(m: Map, *args, **kwargs) -> List[Direction]:
        """
        Abstract method to solve a map. It must return a list of Direction to solve the map.
        This method should be implemented by subclasses.
        """
        raise NotImplementedError(
            "This method should be overridden by subclasses.")
