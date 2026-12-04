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

print(sum(("roygbv".index(A[n]) - "roygbv".index(A[n-1] if n > 0 else 'r')) % 6 or 6 for n in range(len(A))))

B = ''.join(c*A.count(c) for c in "rvbgyo")

print(sum(("roygbv".index(B[n]) - "roygbv".index(B[n-1] if n > 0 else 'r')) % 6 or 6 for n in range(len(B))))