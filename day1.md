# Day 1 - Dusty Shed

## The Problem

Find the three most common IDs in a list (Part 1) and the three least common (Part 2), then multiply each group together.

## Original Solution

The original approach used a plain dict to manually track occurrences of each ID:

```python
occurrence_tracker: dict[str, int] = {}

with open("data/day1.txt", "r") as f:
    while True:
        line = f.readline().strip()
        if not line:
            break
        occurrence_tracker.setdefault(line, 0)
        occurrence_tracker[line] += 1

items = list(occurrence_tracker.items())
items.sort(key=lambda kv: kv[1], reverse=True)

part1_result = 1
for item in items[:3]:
    part1_result *= int(item[0])

part2_result = 1
for item in items[-3:]:
    part2_result *= int(item[0])
```

The IDs were stored as strings throughout, with `int()` conversion only applied to the six values actually used in the final multiplication. This was a deliberate choice to avoid unnecessary conversions across the full input.

## Refactoring

This solution was refactored with AI assistance (Claude Code).

The main changes:

1. **`collections.Counter` instead of a manual dict** — `Counter` is the standard library tool for exactly this use case. It removes the need for `setdefault` and the manual increment, and provides `most_common()` which returns items sorted by frequency out of the box.

2. **`math.prod` instead of a manual multiply loop** — replaces the `result = 1` / `for` loop pattern with a single expression.

3. **Generator expression for file reading** — `Counter(line.strip() for line in f if line.strip())` was suggested as a cleaner alternative to the `while True` / `readline` loop. The generator is lazy (processes one line at a time) so it has the same memory profile as the original loop — the concern about loading the whole file into memory only applies to list comprehensions (`[]`), not generator expressions (`()`). The `while` loop was ultimately kept as it makes the streaming behaviour explicit.

The string key strategy was preserved: IDs stay as strings in the `Counter`, and `int()` is only called on the six values fed into `math.prod`.

## Final Solution

```python
from collections import Counter
from math import prod

IS_TEST = False

counter = Counter()

# create a tracker to track occurrences of each number
with open(f"data/day1{'_test' if IS_TEST else ''}.txt","r") as f:
    counter = Counter(line.strip() for line in f)

most_common = counter.most_common()

part1_result = prod(int(id_) for id_, _ in most_common[:3])
part2_result = prod(int(id_) for id_, _ in most_common[-3:])

print(f"Part 1 - {part1_result}")
print(f"Part 2 - {part2_result}")
```
