from __future__ import annotations

from src.components import Direction, Map, Validator
from src.solvers import BFSSolver


def main() -> None:
    m = Map.from_file("data/maps/map01")
    print(m)
    print("===============")

    path = BFSSolver(m).solve()
    print("Solution found:")
    print(path)

    print("===============")
    print("checking solution")
    if not Validator(m).validate_solution(path):
        print(f"Incorect solution: {path}")
    else:
        print("correct solution! :)")


if __name__ == "__main__":
    main()
