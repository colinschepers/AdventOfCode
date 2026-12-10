import re
from z3 import Reals, Solver

from utils import get_input

_RE_NAMES = re.compile(r"[A-Z]+")
_RE_ABSOLUTE_LOCATION = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
_RE_RELATIVE_LOCATION = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
_RE_BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


lines = get_input(2026, 7)

names = sorted({name for name in _RE_NAMES.findall(" ".join(lines))})
vars = {name: var for name, var in zip(names, Reals(names))}

solver_x = Solver()
solver_y = Solver()

for line in lines:
    if match := _RE_ABSOLUTE_LOCATION.fullmatch(line):
        name, x, y = match.groups()
        solver_x.add(vars[name] == int(x))
        solver_y.add(vars[name] == int(y))
    elif match := _RE_RELATIVE_LOCATION.fullmatch(line):
        name, dx, dy, other = match.groups()
        solver_x.add(vars[name] == vars[other] + int(dx))
        solver_y.add(vars[name] == vars[other] + int(dy))
    elif match := _RE_BETWEEN.fullmatch(line):
        name, left, right = match.groups()
        solver_x.add(vars[name] == (vars[left] + vars[right]) / 2)
        solver_y.add(vars[name] == (vars[left] + vars[right]) / 2)

solver_x.check()
model_x = solver_x.model()

solver_y.check()
model_y = solver_y.model()

print(f"{model_x[vars['SHOVEL']]},{model_y[vars['SHOVEL']]}")
print(f"{model_x[vars['X']]},{model_y[vars['X']]}" if "X" in vars else "X not found")
