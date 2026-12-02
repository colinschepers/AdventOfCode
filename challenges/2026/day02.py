from collections import Counter
from itertools import pairwise

from utils import get_input

MAX_DISTANCE = 6
DISTANCES = {
    (c1, c2): MAX_DISTANCE if c1 == c2 else (j - i) % MAX_DISTANCE
    for i, c1 in enumerate("roygbv")
    for j, c2 in enumerate("roygbv")
}


def furthest_distance(program: str) -> int:
    total = 0
    current: str = "r"
    counts = Counter(program)

    while counts:
        furthest = max(counts, key=lambda c: DISTANCES[current, c])
        total += DISTANCES[current, furthest] + (counts[furthest] - 1) * MAX_DISTANCE
        current = furthest
        counts.pop(current)

    return total


program = get_input(2026, 2)[0]

print(sum(DISTANCES[a, b] for a, b in pairwise("r" + program)))
print(furthest_distance(program))
