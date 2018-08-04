import unittest

from solution import BrowserHistory


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        history = BrowserHistory('a')
        history.visit('b')
        history.visit('c')
        self.assertEqual(history.back(1), 'b')
        history.visit('d')
        self.assertEqual(history.forward(4), 'd')
        self.assertEqual(history.back(9), 'a')

    def test_case_2(self):
        history = BrowserHistory('home')
        self.assertEqual(history.forward(8), 'home')
        with self.assertRaises(ValueError):
            history.back(-1)


if __name__ == "__main__":
    unittest.main()
