from __future__ import annotations

import unittest

from src.components import Direction


class TestDirection(unittest.TestCase):

    def test_next_position_up(self):
        d = Direction.UP
        size = 7
        pos = 17

        self.assertEqual(d.next_position(pos, size), pos - size * 2)

    def test_next_position_down(self):
        d = Direction.DOWN
        size = 7
        pos = 17

        self.assertEqual(d.next_position(pos, size), pos + size * 2)

    def test_next_position_left(self):
        d = Direction.LEFT
        size = 7
        pos = 17

        self.assertEqual(d.next_position(pos, size), pos - 2)

    def test_next_position_right(self):
        d = Direction.RIGHT
        size = 7
        pos = 17

        self.assertEqual(d.next_position(pos, size), pos + 2)

    def test_next_operator_up(self):
        d = Direction.UP
        size = 7
        pos = 12

        self.assertEqual(d.next_operator(pos, size), pos - size)

    def test_next_operator_down(self):
        d = Direction.DOWN
        size = 7
        pos = 12

        self.assertEqual(d.next_operator(pos, size), pos + size)

    def test_next_operator_left(self):
        d = Direction.LEFT
        size = 7
        pos = 12

        self.assertEqual(d.next_operator(pos, size), pos - 1)

    def test_next_operator_right(self):
        d = Direction.RIGHT
        size = 7
        pos = 12

        self.assertEqual(d.next_operator(pos, size), pos + 1)

    def test_is_inside_up(self):
        d = Direction.UP
        size = 7
        pos = 6

        self.assertFalse(d.is_inside(pos, size))

        pos = 15

        self.assertTrue(d.is_inside(pos, size))

    def test_is_inside_down(self):
        d = Direction.DOWN
        size = 7
        pos = 46

        self.assertFalse(d.is_inside(pos, size))

        pos = 15

        self.assertTrue(d.is_inside(pos, size))

    def test_is_inside_left(self):
        d = Direction.LEFT
        size = 7
        pos = 0

        self.assertFalse(d.is_inside(pos, size))

        pos = 16

        self.assertTrue(d.is_inside(pos, size))

    def test_is_inside_right(self):
        d = Direction.RIGHT
        size = 7
        pos = 7

        self.assertFalse(d.is_inside(pos, size))

        pos = 2

        self.assertTrue(d.is_inside(pos, size))

    def test_clean_path(self):
        path = [Direction.DOWN, Direction.UP, Direction.DOWN, Direction.DOWN]
        c_path = Direction.clean_path(path)

        self.assertEqual(c_path, [Direction.DOWN, Direction.DOWN])

    def test_clean_path_long(self):
        path = [Direction.DOWN, Direction.UP, Direction.DOWN,
                Direction.LEFT, Direction.RIGHT, Direction.LEFT, Direction.UP, Direction.DOWN]
        c_path = Direction.clean_path(path)

        self.assertEqual(
            c_path, [Direction.DOWN, Direction.LEFT, Direction.UP, Direction.DOWN])
