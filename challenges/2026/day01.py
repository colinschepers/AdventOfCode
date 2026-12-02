from collections import Counter
from math import prod

from utils import get_input

ids = [int(_id) for _id in get_input(2026, 1, from_file=True)]
sorted_ids = [_id for _id, _ in Counter(ids).most_common()]

print(prod(sorted_ids[:3]))
print(prod(sorted_ids[-3:]))
