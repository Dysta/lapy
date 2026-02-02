from __future__ import annotations

from collections import deque
from random import choice
from typing import List, Optional, Set

from src.components import Direction, Map, Operator

from .base_solver import BaseSolver
from .solver_exception import NoPathFoundException


class BFSSolver(BaseSolver):
    MAX_DEPTH = 10
    VALID_DIR = [d for d in Direction if d is not Direction.UNDEFINED]

    def solve(self, *args, **kwargs) -> List[Direction]:
        """
        Solve the map using a breadth-first search algorithm (BFS).
        """

        def _bfs(m: Map, direction: Direction, path: List[Direction]) -> List[Direction]:
            print(f"score : {m.actual_score}")

            if m.game_over():
                return path

            if m.apply_operator(direction):
                path += [direction]

            nxt_choices = [d for d in BFSSolver.VALID_DIR]
            nxt_choices.remove(direction.invert())

            nxt_dir = choice(nxt_choices)
            print(f"next dir : {nxt_dir}")
            next_pos = nxt_dir.next_position(m.position, m.size)

            _bfs(m, nxt_dir, path)

            return path

        path = _bfs(self.map, choice(BFSSolver.VALID_DIR),
                    [])
        print(f"long path : {path}")
        c_path = Direction.clean_path(path)
        print(f"cleaned path : {c_path}")
        return c_path
