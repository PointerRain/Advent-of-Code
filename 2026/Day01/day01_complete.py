"""
Advent of Code 2026
day01: Dusty Shed
https://adventofcode.com/2026/day/1

Part 1:
    Given a list of numbers, calculate the three most common numbers of the list.
    :return: The product of the three most common numbers.
    :rtype: int
Part 2:
    Same as part 1, except the three least common elements.
    :return: The product of the three least common numbers.
    :rtype: int
"""

from math import prod

with open('day01.txt') as f:
    A = [int(a.strip()) for a in f.readlines()]

a = prod([i for i in sorted(set(A), key=A.count)[:3]])
b = prod([i for i in sorted(set(A), key=A.count)[-3:]])
print(a, b)