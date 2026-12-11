from typing import Sequence

from utils import get_input

Range = tuple[int, int]


def merge_intervals(intervals: list[Range]) -> list[Range]:
    merged = []
    for low, high in intervals:
        prev_low, prev_high = merged[-1] if merged else (9E99, 9E99)
        if low <= prev_high + 1 and high >= prev_low - 1:
            merged[-1] = (min(low, prev_low), max(high, prev_high))
        else:
            merged.append((low, high))
    return merged


def calculate_intervals(intervals: list[Range], line: str) -> list[Range]:
    new_intervals = []
    parts = line.split()

    for low, high in intervals:
        new_low = low - int(parts[4]) if parts[3] == '+' else int(parts[2]) - low
        new_high = high - int(parts[4]) if parts[3] == '+' else int(parts[2]) - high
        new_low, new_high = min(new_low, new_high), max(new_low, new_high)

        if len(parts) <= 5:
            new_intervals.append((new_low, new_high))
        elif parts[-2] == '>':
            new_intervals.append((max(new_low, int(parts[-1]) + 1), new_high))
            new_intervals.append((low, min(high, int(parts[-1]))))
        elif parts[-2] == '<':
            new_intervals.append((new_low, min(new_high, int(parts[-1]) - 1)))
            new_intervals.append((max(low, int(parts[-1])), high))

    new_intervals = sorted((low, high) for low, high in new_intervals if low <= high)

    return merge_intervals(new_intervals)


def solve_1(lines: Sequence[str], item_nr: int) -> int:
    acc = item_nr
    for line in lines:
        parts = line.split()
        if (
            len(parts) <= 5 or
            (parts[-2] == "<" and acc < int(parts[-1])) or
            (parts[-2] == ">" and acc > int(parts[-1]))
        ):
            acc = acc + int(parts[4]) if parts[3] == "+" else int(parts[2]) - acc
    return acc


def solve_2(lines: Sequence[str], item_nr: int) -> int:
    intervals = [(item_nr, item_nr)]
    for i, line in enumerate(reversed(lines)):
        intervals = calculate_intervals(intervals, line)
    return sum(high - low + 1 for low, high in intervals)


lines = get_input(2026, 11)

print(solve_1(lines, 2026))
print(solve_2(lines, 2026))
