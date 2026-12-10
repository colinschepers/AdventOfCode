import re
from functools import reduce
from itertools import product

from utils import get_input


def apply(value: str, button: str) -> str:
    if button == "[bksp]":
        return "0" if len(value) == 1 else value[:-1]
    elif button == "[oct]":
        return oct(int(value))[2:]
    elif m := re.match(r"\[(\d)->(\d)\]", button):
        return value.replace(m[1], m[2])
    elif button[1] == "*":
        return str(int(value) * int(button[2]))
    elif button[1] == "/":
        return str(int(value) // int(button[2]))
    else:
        return button[1] if value == "0" else value + button[1]


def get_numbers_by_press_limit(buttons: list[str], presses: int) -> set[int]:
    return {
        int(reduce(lambda x, y: apply(x, y), buttons_to_press, "0"))
        for buttons_to_press in product(buttons, repeat=presses)
    }


def get_numbers_by_digit_limit(buttons: list[str], max_digits: int) -> set[int]:
    numbers = {"0"}
    stack = [("0", 0)]
    while stack:
        value, presses = stack.pop()
        for button in buttons:
            new_value = apply(value, button)
            if new_value not in numbers and len(new_value) <= max_digits:
                numbers.add(new_value)
                stack.append((new_value, presses + 1))
    return {int(x) for x in numbers}


buttons = get_input(2026, 5)[0].split(" ")

print(sum(get_numbers_by_press_limit(buttons, presses=3)))
print(sum(get_numbers_by_digit_limit(buttons, max_digits=4)))
