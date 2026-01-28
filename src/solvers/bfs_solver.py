from __future__ import annotations

from collections import deque
from random import choice
from typing import List, Optional, Set

from src.components import Direction, Map, Operator

from .base_solver import BaseSolver
from .solver_exception import NoPathFoundException


class BFSSolver(BaseSolver):
    MAX_DEPTH = 10

    def solve(self, *args, **kwargs) -> List[Direction]:
        """
        Solve the map using a breadth-first search algorithm (BFS).
        """

        def _bfs(m: Map, direction: Direction, path: List[Direction], visited: Set[int]) -> List[Direction]:
            visited.add(m.position)
            print(visited)
            print(direction)

            if m.game_over():
                return path

            if direction != Direction.UNDEFINED and m.apply_operator(direction):
                path += [direction] if direction != Direction.UNDEFINED else []

                nxt_dir = choice(list(Direction))
                next_position = nxt_dir.next_position(m.position, m.size)

                if m.get_operator(nxt_dir) != Operator.UNDEFINED and next_position not in visited:
                    _bfs(m, nxt_dir, path, visited)

            return path

        return _bfs(self.map, Direction.DOWN, [], {self.map.position})
