import unittest

from calculator import evaluate


class TestEvaluate(unittest.TestCase):
    def test_basic_operators(self):
        self.assertEqual(evaluate("1 + 2"), 3)
        self.assertEqual(evaluate("10 - 4"), 6)
        self.assertEqual(evaluate("3 * 5"), 15)
        self.assertEqual(evaluate("8 / 2"), 4)
        self.assertEqual(evaluate("7 % 3"), 1)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)

    def test_float_and_negative_numbers(self):
        self.assertAlmostEqual(evaluate("1.5 + 2.25"), 3.75)
        self.assertEqual(evaluate("-5 + 3"), -2)
        self.assertEqual(evaluate("+7"), 7)

    def test_whole_float_results_become_int(self):
        self.assertEqual(evaluate("10 / 5"), 2)
        self.assertIsInstance(evaluate("10 / 5"), int)

    def test_empty_and_invalid_expressions(self):
        with self.assertRaises(ValueError):
            evaluate("")
        with self.assertRaises(ValueError):
            evaluate("2 +")
        with self.assertRaises(ValueError):
            evaluate("hello")

    def test_disallows_non_arithmetic(self):
        with self.assertRaises(ValueError):
            evaluate("__import__('os')")
        with self.assertRaises(ValueError):
            evaluate("2 ** 3")

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")


if __name__ == "__main__":
    unittest.main()
