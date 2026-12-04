"""
Advent of Code 2026
day02: Fulminating Farmland
https://adventofcode.com/2026/day/2

Part 1:
    There is a repeating sequence of waypoints in the order r-o-y-g-b-v-...
    Given a sequence of waypoints, determine the distance travelled
        if a pointer always moves to the next matching waypoint.
    :return: The distance travelled by following the waypoint sequence.
    :rtype: int
Part 2:
    Rearrange the sequence of waypoints so the maximum distance is reached. Determine the distance travelled with this
        new sequence.
    :return: The maximum possible distance by rearranging the waypoints
    :rtype: int
"""

with open('day02.txt') as f:
    A = f.readline()

colours = "roygbv"

# print(A)
count = 1
current_colour = 1
for a in A:
    while True:
        if a != colours[current_colour]:
            print(f"Expected {colours[current_colour]}, got {a}")
            count += 1
            current_colour = (current_colour + 1) % 6
        else:
            print(f"Found {a}! Travelled {count}!")
            count += 1
            current_colour = (current_colour + 1) % 6
            break

print(count-1)

counts = {c: A.count(c) for c in colours}

# print(A)
print(counts)
new_pattern = "r"*counts['r'] + "v"*counts['v'] + "b"*counts['b'] + 'g'*counts['g'] + 'y'*counts['y'] + 'o'*counts['o']
print(new_pattern)
count = 1
current_colour = 1
for a in new_pattern:
    while True:
        if a != colours[current_colour]:
            # print(f"Expected {colours[current_colour]}, got {a}")
            count += 1
            current_colour = (current_colour + 1) % 6
        else:
            # print(f"Found {a}! Travelled {count}!")
            count += 1
            current_colour = (current_colour + 1) % 6
            break

print(count-1)