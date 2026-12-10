from utils import get_input


def is_valid(barcode: str, length: int) -> bool:
    for start_idx in range(length):
        char = "?"
        for idx in range(start_idx, len(barcode), length):
            if barcode[idx] == "?":
                continue
            elif char == "?":
                char = barcode[idx]
            elif char != barcode[idx]:
                return False
    return True


def solve(barcode: str) -> int:
    for length in range(1, len(barcode)):
        if is_valid(barcode, length):
            return length
    return len(barcode)


lines = get_input(2026, 4)

print(sum(solve(line) for line in lines))
print(solve("".join(lines)))
