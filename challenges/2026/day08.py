from math import sqrt

from utils import get_input


def get_char(seed: str, idx: int) -> str:
    while idx >= len(seed):
        offset = 2 * (idx - len(seed))
        step = int(sqrt(offset))
        while step * (step + 1) <= offset:
            step += 1
        idx = (2 * step - 2) - (idx - (len(seed) + step * (step - 1) // 2))
    return seed[idx]


lines = get_input(2026, 8)
seed = lines[0].split(" ")[-1]
start = int(lines[1].split(" ")[-1])
length = int(lines[2].split(" ")[-1])
offset = 100000000000000

print("".join(get_char(seed, i - 1) for i in range(start, start + length)))
print("".join(get_char(seed, i - 1 + offset) for i in range(start, start + length)))
