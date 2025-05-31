from __future__ import annotations

from src.components import Direction, Map, Operator
from src.solvers import BFSSolver


def main() -> None:
    m = Map.from_file("data/maps/map01")
    print(m)

    path = BFSSolver.solve(m)
    print("Path to goal:", path)


if __name__ == "__main__":
    main()
