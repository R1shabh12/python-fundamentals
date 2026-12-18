# Python Fundamentals

Seven short, standalone Python exercises, with a command-line demo and unit tests. No third-party packages are needed.

| Topic | Exercises |
| --- | --- |
| Loops and numbers | Factorial, trial-division primality, Fibonacci |
| Strings and dictionaries | Palindrome checking, word counts |
| Search and recursion | Binary search, Euclid's algorithm for GCD |

## Run the demo

From the repository directory:

```sh
python main.py
```

The demo prints `5! = 120`, the first ten Fibonacci numbers, and a binary search that finds `7` at index `2` in `[1, 4, 7, 9]`.

Each function can be imported separately. Binary search assumes a sorted input and returns `-1` when the target is absent. Word counts lowercase and split on whitespace, so punctuation is not removed.

## Tests

```sh
python -m unittest discover -s tests
```
