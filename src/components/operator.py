from __future__ import annotations

from enum import StrEnum
from typing import Callable


class Operator(StrEnum):
    PLUS = "+"
    MINUS = "-"
    DIVIDE = "/"
    MULTIPLY = "*"
    UNDEFINED = " "

    def invert(self) -> Operator:
        """
        Returns the inverse operator.
        """
        mapping = {
            Operator.PLUS: Operator.MINUS,
            Operator.MINUS: Operator.PLUS,
            Operator.MULTIPLY: Operator.DIVIDE,
            Operator.DIVIDE: Operator.MULTIPLY,
        }
        return mapping.get(self, Operator.UNDEFINED)

    def apply(self, x: int, y: int) -> int:
        """
        Applies the operator to two integers and returns the result.
        If the operator is UNDEFINED, it returns the first integer.
        """
        actions = {
            Operator.PLUS: lambda x, y: x + y,
            Operator.MINUS: lambda x, y: x - y,
            Operator.MULTIPLY: lambda x, y: x * y,
            Operator.DIVIDE: lambda x, y: x // y if y != 0 else 1,  # ? Avoid division by zero
        }
        return actions.get(self, lambda x, y: x)(x, y)

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"Operator.{self.name}(value='{self.value}')"
