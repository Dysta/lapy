from __future__ import annotations

import random
import unittest

from src.components import Operator


class TestOperator(unittest.TestCase):

    def test_invert(self):
        o_add = Operator("+")
        o_min = Operator("-")
        o_div = Operator("/")
        o_mul = Operator("*")

        self.assertEqual(o_add.invert(), o_min)
        self.assertEqual(o_min.invert(), o_add)
        self.assertEqual(o_div.invert(), o_mul)
        self.assertEqual(o_mul.invert(), o_div)

    def test_apply(self):
        o_add = Operator("+")
        o_min = Operator("-")
        o_div = Operator("/")
        o_mul = Operator("*")

        a, b = random.randint(0, 100), random.randint(0, 100)

        self.assertEqual(o_add.apply(a, b), a + b)
        self.assertEqual(o_min.apply(a, b), a - b)
        self.assertEqual(o_mul.apply(a, b), a * b)
        self.assertEqual(o_div.apply(a, b), a // b)

    def test_apply_div_zero(self):
        a = random.randint(1, 100)
        b = 0

        o_div = Operator("/")

        # ? apply div to 0 should always return a
        self.assertEqual(o_div.apply(a, b), a)
