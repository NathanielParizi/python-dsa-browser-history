# Design Browser History in Python

Navigate by index and discard forward history when visiting a new page.

## Worked test case

```python
import unittest
from solution import BrowserHistory

class Example(unittest.TestCase):
    def test_example(self):
        history = BrowserHistory('a')
        history.visit('b')
        history.visit('c')
        self.assertEqual(history.back(1), 'b')
        history.visit('d')
        self.assertEqual(history.forward(4), 'd')
        self.assertEqual(history.back(9), 'a')
```

## Big O complexity

O(1) back and forward. Visit takes amortized O(f + 1) for f discarded forward entries. O(n) storage for retained pages.

## Run the tests

```sh
python3 -m unittest -v
```
