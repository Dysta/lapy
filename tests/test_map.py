from __future__ import annotations

import unittest

from src.components import Direction, Map, Operator


class TestMap(unittest.TestCase):

    def test_map_from_file(self) -> None:
        m = Map.from_file("data/maps/map01")

        self.assertIsInstance(m, Map)
        self.assertEqual(m.level, 1)
        self.assertEqual(m.size, 7)
        self.assertEqual(m.goal_score, 20)
        self.assertEqual(m.starting_score, 3)
        self.assertEqual(m.actual_score, 3)
        self.assertEqual(m.position, 2)
        self.assertEqual(len(m.grid), m.size * m.size)

    def test_get_operator(self) -> None:
        m = Map.from_file("data/maps/map01")

        self.assertEqual(m.get_operator(Direction.RIGHT), Operator.MULTIPLY)

        self.assertEqual(m.get_operator(
            Direction.LEFT), Operator.PLUS)

        self.assertEqual(m.get_operator(
            Direction.UP), Operator.UNDEFINED)

        self.assertEqual(m.get_operator(
            Direction.DOWN), Operator.MULTIPLY)

    def test_get_operator_edge(self) -> None:
        m = Map.from_file("data/maps/map01")

        m.position = 6
        self.assertEqual(m.get_operator(Direction.RIGHT), Operator.UNDEFINED)

        m.position = 0
        self.assertEqual(m.get_operator(Direction.LEFT), Operator.UNDEFINED)

        m.position = 2
        self.assertEqual(m.get_operator(Direction.UP), Operator.UNDEFINED)

        m.position = 46
        self.assertEqual(m.get_operator(Direction.DOWN), Operator.UNDEFINED)

    def test_apply_operator(self) -> None:
        m = Map.from_file("data/maps/map01")

        old_operator = m.get_operator(Direction.RIGHT)
        self.assertEqual(old_operator, Operator.MULTIPLY)

        self.assertTrue(m.apply_operator(Direction.RIGHT))
        self.assertEqual(m.actual_score, 15)  # ? 3 * 5 = 15

    def test_apply_operator_down(self) -> None:
        m = Map.from_file("data/maps/map01")

        old_operator = m.get_operator(Direction.DOWN)
        self.assertEqual(old_operator, Operator.MULTIPLY)

        self.assertTrue(m.apply_operator(Direction.DOWN))
        self.assertEqual(m.actual_score, 21)  # ? 3 * 7 = 15

    def test_apply_operator_reverse(self) -> None:
        m = Map.from_file("data/maps/map01")

        self.assertEqual(m.get_operator(Direction.RIGHT), Operator.MULTIPLY)

        self.assertTrue(m.apply_operator(Direction.RIGHT))
        self.assertEqual(m.actual_score, 15)

        self.assertEqual(m.get_operator(Direction.LEFT), Operator.DIVIDE)

    def test_apply_operator_invalid(self) -> None:
        m = Map.from_file("data/maps/map01")

        m.position = 6
        self.assertEqual(m.actual_score, 8)
        self.assertFalse(m.apply_operator(Direction.RIGHT))
        self.assertEqual(m.actual_score, 8)

    def test_game_over(self) -> None:
        m = Map.from_file("data/maps/map01")

        self.assertFalse(m.game_over())

        m.apply_operator(Direction.RIGHT)
        m.apply_operator(Direction.RIGHT)
        m.apply_operator(Direction.DOWN)

        self.assertTrue(m.game_over())
