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

count = 0

colours = 'roygbv'

def pattern_matches(pattern: str, target: str) -> bool:
    reps = len(target) // len(pattern)
    reps += 1
    for n, c in enumerate(target):
        if c == '?':
            continue
        if c != pattern[n % len(pattern)]:
            return False
    return True


def check_pattern(line: str) -> int:
    print(line)
    line = line.rstrip('?')
    if len(set(line.replace('?', ''))) <= 1:
        print("EASY", line)
        return 1

    if line[0] != '?':
        patterns = [line[0]]
    else:
        patterns = list(colours)
    while patterns:
        pattern = patterns.pop(0)
        if len(pattern) >= len(line):
            print("LONG", pattern, line)
            break
        if pattern_matches(pattern, line):
            print("MATCH", pattern, line)
            return len(pattern)
        if line[len(pattern)] != '?':
            patterns.append(pattern + line[len(pattern)])
        else:
            extensions = [pattern + c for c in colours]
            patterns.extend(extensions)
    else:
        print("EXHAUSTED", line)
    return len(line)


def check_pattern2(line):
    for n in range(1, len(line)):
        chunks = [line[i:i+n] for i in range(0, len(line), n)]
        chunksT = []
        for i in range(len(chunks[0])):
            pattern = ''
            for c in chunks:
                if len(c) <= i:
                    continue
                pattern += (c[i])
            chunksT.append(pattern)
        if all(len(set(c.replace('?', ''))) <= 1 for c in chunksT):
            return n
    return len(line)



print(sum([check_pattern(line) for line in A]))

line = ''.join(A)
print(line)

print(check_pattern2(''.join(A)))

"""
rro???g?g?????r?
??????g???yy?v?o
???vb?g???y??v?o
r????r?o????????
r??v?r
"""