from collections import Counter
from math import prod

IS_TEST = False

# create a tracker to track occurrences of each number
with open(f"data/day1{'_test' if IS_TEST else ''}.txt","r") as f:
    counter = Counter(line.strip() for line in f)

# get most common
most_common = counter.most_common()

# initialise result
part1_result = prod(int(id_) for id_, _ in most_common[:3])
part2_result = prod(int(id_) for id_, _ in most_common[-3:])

print(f"Part 1 - {part1_result}")
print(f"Part 2 - {part2_result}")