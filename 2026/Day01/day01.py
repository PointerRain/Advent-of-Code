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

with open('day01.txt') as f:
    A = f.readlines()
    A = [a.strip() for a in A]
    A = [int(a) for a in A]

# Part 1
counts = {}
for a in A:
    counts[a] = counts.get(a, 0) + 1

s = sorted(counts.items(), key=lambda item: item[1], reverse=False)
n = int(s[0][0]) * int(s[1][0]) * int(s[2][0])
print(n)