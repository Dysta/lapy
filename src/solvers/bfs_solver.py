from __future__ import annotations

from collections import deque
from typing import List, Optional, Set

from src.components import Direction, Map, Operator

from .base_solver import BaseSolver


class BFSSolver(BaseSolver):
    MAX_DEPTH = 10

    def solve(self, *args, **kwargs) -> List[Direction]:
        """
        Solve the map using a breadth-first search algorithm.
        Returns a list of Directions to reach the goal.
        """
        def _bfs(m: Map, direction: Direction, path: List[Direction], visited: Set[int]) -> List[Direction]:
            visited.add(m.position)
            print(visited)
            print(direction)

            if m.game_over():
                return path

            if direction != Direction.UNDEFINED and not m.apply_operator(direction):
                return

            path += [direction] if direction != Direction.UNDEFINED else []

            for d in Direction:
                if d == Direction.UNDEFINED:
                    continue

                next_position = m.position + (m.size * 2 if d == Direction.DOWN else
                                              -m.size * 2 if d == Direction.UP else
                                              2 if d == Direction.RIGHT else
                                              -2 if d == Direction.LEFT else 0)

                if m.get_operator(d) != Operator.UNDEFINED and next_position not in visited:
                    _bfs(m, d, path, visited)

            return path

        return _bfs(self.map, Direction.UNDEFINED, [], {self.map.position})
