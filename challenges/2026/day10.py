from bisect import insort
from dataclasses import dataclass
from functools import cached_property
from math import prod
from typing import Sequence

from utils import get_input, split_lines, iter_grid, Coordinate

DIRS = ((0, 1), (1, 0), (-1, 0), (0, -1))


@dataclass
class Region:
    accessible: set[Coordinate]
    shelters: set[Coordinate]
    robots: set[Coordinate]

    @cached_property
    def distances_to_shelter(self) -> dict[Coordinate, int]:
        distances = {location: 0 for location in self.shelters}
        stack: list[Coordinate] = [location for location in self.shelters]
        while stack:
            r, c = stack.pop(0)
            for dr, dc in DIRS:
                r2, c2 = (r + dr, c + dc)
                if (r2, c2) in self.accessible and (r2, c2) not in distances:
                    distances[(r2, c2)] = distances[(r, c)] + 1
                    stack.append((r2, c2))
        return distances

    @classmethod
    def from_lines(cls, lines: Sequence[str]) -> "Region":
        accessible, shelters, robots = set(), set(), set()
        for r, c in iter_grid(lines):
            if lines[r][c] != "#":
                accessible.add((r, c))
            if lines[r][c] == "@":
                robots.add((r, c))
            elif lines[r][c] == "S":
                shelters.add((r, c))
        return Region(accessible=accessible, robots=robots, shelters=shelters)


def solve_1(region: Region) -> int:
    return sum(region.distances_to_shelter[location] for location in region.robots)


def solve_2(region: Region) -> int:
    robot_cache = set()
    h_start = max(region.distances_to_shelter[robot] for robot in region.robots)
    queue = [(h_start, 0, h_start, tuple(region.robots))]
    while queue:
        f, g, h, robots = queue.pop(0)
        g = -g

        if h == 0:
            return g
        if robots in robot_cache:
            continue
        robot_cache.add(robots)

        for dr, dc in DIRS:
            robots_new = tuple(
                (r + dr, c + dc) if (r + dr, c + dc) in region.accessible else (r, c)
                for r, c in robots
            )
            g_new = g + 1
            h_new =  max(region.distances_to_shelter[robot] for robot in robots_new)
            insort(queue, (g_new + h_new, -g_new, h_new, robots_new))

    raise RuntimeError("No solution found")


region_lines = split_lines(get_input(2026, 10))
regions = [Region.from_lines(lines) for lines in region_lines]

print(prod(solve_1(region) for region in regions))
print(prod(solve_2(region) for region in regions))
