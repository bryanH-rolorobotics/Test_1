import unittest

from stats import mean, median, mode


class TestMean(unittest.TestCase):
    def test_happy_path(self):
        self.assertEqual(mean([1, 2, 3, 4]), 2.5)

    def test_empty_input(self):
        with self.assertRaises(ValueError) as ctx:
            mean([])
        self.assertEqual(str(ctx.exception), "empty input")


class TestMedian(unittest.TestCase):
    def test_happy_path_odd_length(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_empty_input(self):
        with self.assertRaises(ValueError) as ctx:
            median([])
        self.assertEqual(str(ctx.exception), "empty input")


class TestMode(unittest.TestCase):
    def test_happy_path(self):
        self.assertEqual(mode([1, 2, 2, 3]), 2)

    def test_tie_returns_smallest(self):
        self.assertEqual(mode([3, 3, 1, 1, 2]), 1)

    def test_empty_input(self):
        with self.assertRaises(ValueError) as ctx:
            mode([])
        self.assertEqual(str(ctx.exception), "empty input")


if __name__ == "__main__":
    unittest.main()
