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

count = 0
seen = set()
for y in range(len(A)):
    for x in range(len(A[y])):
        if A[y][x] == '.':
            continue
        for xd in range(0, len(A[y])):
            for yd in range(0, len(A)):
                if (x, y, xd, yd) in seen:
                    continue
                if xd + yd <= 0:
                    continue
                if not (0 <= y+yd < len(A)) or not (0 <= x + xd < len(A[y])):
                    continue
                if not (0 <= y+yd+xd < len(A)) or not (0 <= x+xd-yd < len(A[y])):
                    continue
                if not (0 <= y+xd < len(A)) or not (0 <= x-yd < len(A[y])):
                    continue
                if A[y+yd][x+xd] == '.':
                    continue
                if A[y+yd+xd][x+xd-yd] == '.':
                    continue
                if A[y+xd][x-yd] == '.':
                    continue
                count += 1
                seen.add((x+xd, y+yd, -yd, xd))

print(count)