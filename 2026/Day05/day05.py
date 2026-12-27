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

fs = [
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

total = 0
seen = set()

for a in fs:
    for b in fs:
        for c in fs:
            n = a(b(c(0)))
            if n not in seen:
                seen.add(n)
                total += n

print(total)

seen = set()
front = {0,}

while front:
    n = front.pop()
    seen.add(n)
    for f in fs:
        nn = f(n)
        if nn > 9999:
            continue
        if nn not in seen and nn not in front:
            front.add(nn)

print(sum(seen))

# explored = set()
# frontier = [0]
#
# while frontier:
#     node = frontier.pop()
#     explored.add(node)
#     for next_node in next_nodes:        # Somehow iterate over next nodes
#         if condition:                   # Some condition specifying we don't continue exploring
#             ...                         # Don't add to the frontier
#         elif next_node not in seen and next_node not in frontier:
#             frontier.append(next_node)