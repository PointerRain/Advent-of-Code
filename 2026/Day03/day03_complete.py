"""
Advent of Code 2026
day03: Foggy Forest
https://adventofcode.com/2026/day/3

Part 1:
    Given a grid of either . or #, return the number of squares that can be formed from #.
    :return: The number of squares the map contains.
    :rtype: int
Part 2:
    Similar to part 1, except squares may be rotated.
    :return: The number of squares the map contains, including rotated ones.
    :rtype: int
"""

with open('day03.txt') as f:
    A = [a.strip() for a in f.readlines()]


result = sum(complex(y+xd < len(A) and not '.' in (A[y][x+xd], A[y+xd][x+xd], A[y+xd][x]),
                sum(not '.' in (A[y+yd][x+xd], A[y+yd+xd][x+xd-yd], A[y+xd][x-yd]) for yd in range(0, min(x+1, len(A) - y - xd))))
         for y in range(len(A))
         for x in range(len(A[y]))
         for xd in range(1, len(A[y]) - x) if A[y][x] == '#')
print(int(result.real), int(result.imag))