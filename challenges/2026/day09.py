from collections import defaultdict

from utils import get_input, iter_grid, Grid, Coordinate

_DIRS = {
    "-": ((0, -1), (0, 1)),
    "|": ((-1, 0), (1, 0)),
    "F": ((1, 0), (0, 1)),
    "7": ((1, 0), (0, -1)),
    "L": ((-1, 0), (0, 1)),
    "J": ((-1, 0), (0, -1)),
}
_PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def init_traces(grid: Grid) -> dict[Coordinate, set[str]]:
    traces = defaultdict(set)

    for r, c in iter_grid(grid):
        traces[(r, c)] = set("-|FL7J")

    for r in range(len(grid)):
        traces[(r, 0)] -= set("-7J")
        traces[(r, len(grid[0]) - 1)] -= set("-FL")

    for c in range(len(grid[0])):
        traces[(0, c)] -= set("|LJ")
        traces[(len(grid) - 1, c)] -= set("|F7")

    for r, c in iter_grid(grid):
        if grid[r][c] != ".":
            place(r, c, grid[r][c], grid, traces)

    return dict(traces)


def place(r: int, c: int, trace: str, grid: Grid, traces: dict[Coordinate, set[str]]) -> None:
    grid[r][c] = trace
    traces[(r, c)] = set()

    if r > 0:
        if trace in "#-F7":
            traces[(r - 1, c)] -= set("|F7")
        elif trace in "|LJ":
            traces[(r - 1, c)] -= set("-LJ")

    if r < len(grid) - 1:
        if trace in "#-LJ":
            traces[(r + 1, c)] -= set("|LJ")
        elif trace in "|F7":
            traces[(r + 1, c)] -= set("-7F")

    if c > 0:
        if trace in "#|FL":
            traces[(r, c - 1)] -= set("-FL")
        elif trace in "-7J":
            traces[(r, c - 1)] -= set("|J7")

    if c < len(grid[0]) - 1:
        if trace in "#|7J":
            traces[(r, c + 1)] -= set("-7J")
        elif trace in "-FL":
            traces[(r, c + 1)] -= set("|FL")


def forces_loop(r: int, c: int, trace: str, grid: Grid) -> bool:
    ends = []
    seen = set()
    stack = [(r, c)]
    while stack:
        r_, c_ = stack.pop(0)
        trace = trace if (r_, c_) == (r, c) else grid[r_][c_]

        if trace == ".":
            ends.append((r_, c_))
            continue

        seen.add((r_, c_))
        for dr, dc in _DIRS[trace]:
            if (r_ + dr, c_ + dc) not in seen:
                stack.append((r_ + dr, c_ + dc))

    return ends[0] == ends[-1]


def prune(grid: Grid, traces: dict[Coordinate, set[str]]) -> None:
    for r, c in iter_grid(grid):
        traces[(r, c)] = {
            trace for trace in  traces[(r, c)]
            if not forces_loop(r, c, trace, grid)
        }


def solve_forced(grid: Grid, traces: dict[Coordinate, set[str]]) -> Grid:
    stack = [loc for loc in iter_grid(grid) if len(traces[loc]) == 1]
    while stack:
        r, c = stack.pop(0)
        trace = traces[(r, c)].pop()
        place(r, c, trace, grid, traces)
        for r_, c_ in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if (r_, c_) in traces and len(traces[(r_, c_)]) == 1 and (r_, c_) not in stack:
                stack.append((r_, c_))
    return grid


def solve_full(grid: Grid, traces: dict[Coordinate, set[str]]) -> Grid:
    while any(len(traces[loc]) > 0 for loc in iter_grid(grid)):
        prune(grid, traces)
        grid = solve_forced(grid, traces)
    return grid


def get_print_times(grid: Grid) -> int:
    return sum(
        _PRINT_TIMES.get(grid[r][c], 0) * (1 + r + c * 1000)
        for r, c in iter_grid(grid)
    )


grid = [[c for c in line] for line in get_input(2026, 9)]
traces = init_traces(grid)

grid = solve_forced(grid, traces)
print(get_print_times(grid))

grid = solve_full(grid, traces)
print(get_print_times(grid))
