"""
Advent of Code 2026
day05: Rhythmic Factory
https://adventofcode.com/2026/day/5

Part 1:
    Using the provided functions and starting from zero, how many results can be obtained by applying at most three functions.
    :return: The sum of all possible results using at most three functions.
    :rtype: int
Part 2:
    Using the provided functions and starting from zero, how many results can be obtained by applying any number of functions,
    as long as the number never goes over 9999.
    :return: The sum of all possible results using any number of functions.
    :rtype: int
"""

from typing import Callable

fs: list[Callable[[int], int]] = [
    lambda x: x * 7,
    lambda x: x * 5,
    lambda x: x // 10,
    lambda x: int(str(x).replace('1', '9')),
    lambda x: int(str(x).replace('0', '2')),
    lambda x: 10 * x + 9,
    lambda x: 10 * x + 7,
    lambda x: int(oct(x)[2:]),
    lambda x: x // 2
]

seen  = {0: 0}
front = [(0,0)]

for n, d in front:
    front += {(nn, seen.setdefault(nn, d+1)) for f in fs if (nn := f(n)) <= 9999 and d < seen.get(nn, 9999)}

print(sum(s for s, d in seen.items() if d <= 3))
print(sum(seen))