from utils import get_input, Grid, iter_grid


def count_squares(grid: Grid, with_rotation: bool = False) -> int:
    height, width, count = len(grid), len(grid[0]), 0
    tree_coordinates = ((r, c) for r, c in iter_grid(grid) if grid[r][c])
    for r, c in tree_coordinates:
        for dr in range(0, min(height - r, c + 1) if with_rotation else 1):
            for dc in range(1, min(width - c, height - r - dr)):
                if grid[r + dr][c + dc] and grid[r + dc][c - dr] and grid[r + dr + dc][c - dr + dc]:
                    count += 1

    return count


grid = [[c == "#" for c in line] for line in get_input(2026, 3)]

print(count_squares(grid))
print(count_squares(grid, with_rotation=True))
