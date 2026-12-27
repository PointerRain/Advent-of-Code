"""
Advent of Code 2026
day04: Perilous Pier
https://adventofcode.com/2026/day/4

Part 1:
    For each code, create a sequence of symbols which when repeated spells out the provided code.
    :return: The sum of the lengths of all sequences.
    :rtype: int
Part 2:
    Concatenate the provided codes. Create a sequence of symbols that spells out the new code.
    :return: The length of the sequence.
    :rtype: int
"""

with open("day04.txt") as f:
    A = [a.strip() for a in f.readlines()]

print(sum(next(n for n in range(1, len(line) + 1) if all(len(set(c) - {'?'}) <= 1 for c in [line[i::n] for i in range(0, n)])) for line in A))

line = ''.join(A)

print(next(n for n in range(1, len(line) + 1) if all(len(set(c) - {'?'}) <= 1 for c in [line[i::n] for i in range(0, n)])))
