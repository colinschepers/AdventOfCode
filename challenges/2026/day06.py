import re
from collections import defaultdict
from itertools import permutations
from typing import Sequence

from more_itertools import first

from utils import get_input


def get_connections(lines: Sequence[str]) -> dict[str, list[str]]:
    connections = defaultdict(list)
    for line in lines:
        from_id, *to_ids = [m[0] for m in re.finditer(r"\d+", line)]
        connections[from_id].extend(to_ids)
        for to_id in to_ids:
            connections[to_id].append(from_id)
    return dict(connections)


def get_distances(connections: dict[str, list[str]], start: str) -> dict[str, int]:
    distances = {start: 0}
    stack = [start]

    while stack:
        current_id = stack.pop(0)
        for to_id in connections[current_id]:
            if to_id not in distances:
                distances[to_id] = distances[current_id] + 1
                stack.append(to_id)

    return distances


def get_base_coordinates(
    connections: dict[str, list[str]], left_top: str, right_top: str
) -> dict[str, tuple[int, int]]:
    distances_lt = get_distances(connections, left_top)
    distances_rt = get_distances(connections, right_top)
    square_length = int(len(connections) ** 0.5)
    ordered_ids = sorted(
        connections,
        key=lambda _id: (distances_lt[_id] + distances_rt[_id], distances_lt[_id])
    )
    return {
        _id: (i % square_length, i // square_length)
        for i, _id in enumerate(ordered_ids)
    }


def shift(
    coordinates: dict[str, tuple[int, int]],
    source_coordinate: tuple[int, int],
    target_coordinate: tuple[int, int]
) -> dict[str, tuple[int, int]]:
    offset_x = source_coordinate[0] - target_coordinate[0]
    offset_y = source_coordinate[1] - target_coordinate[1]
    return {
        _id: (x - offset_x, y - offset_y)
        for _id, (x, y) in coordinates.items()
    }


def get_midpoint_id(connections: dict[str, list[str]]) -> str:
    corners = [_id for _id, to_ids in connections.items() if len(to_ids) == 2]
    base_coordinates = get_base_coordinates(connections, corners[0], corners[2])
    square_length = int(len(connections) ** 0.5)
    mid_point = square_length // 2, square_length // 2
    return first(_id for _id, coord in base_coordinates.items() if coord == mid_point)


def get_coordinates(
    connections: dict[str, list[str]],
    target_coordinates: dict[str, tuple[int, int]]
) -> dict[str, tuple[int, int]]:
    corners = [_id for _id, to_ids in connections.items() if len(to_ids) == 2]
    for left_top, right_top in permutations(corners, 2):
        base_coordinates = get_base_coordinates(connections, left_top, right_top)
        target_id = first(target_coordinates)
        coordinates = shift(
            base_coordinates, base_coordinates[target_id], target_coordinates[target_id]
        )
        actual_coordinates = {_id: coordinates[_id] for _id in target_coordinates}
        if target_coordinates == actual_coordinates:
            return coordinates
    raise ValueError("No valid coordinates found for the given target coordinates.")


connections = get_connections(get_input(2026, 6))

if len(connections) <= 10:
    target_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    target_id = "7"
else:
    target_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    target_id = "2026"

print(get_midpoint_id(connections))
print("{},{}".format(*get_coordinates(connections, target_coordinates)[target_id]))
