from __future__ import annotations

from src.components import Direction, Map, Operator
from src.solvers import BFSSolver


def main() -> None:
    m = Map.from_file("data/maps/map01")
    print(m)
    print("===========")

    print(m.get_operator(Direction.RIGHT))

    # path = BFSSolver(m).solve()
    # print(path)

    # for d in path:
    #     print(m)
    #     m.apply_operator(d)
    # print(m)


if __name__ == "__main__":
    main()
