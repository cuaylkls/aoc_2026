IS_TEST = False

# create a tracker to track occurrences of each number
occurrence_tracker: dict[str, int] = {}

with open(f"data/day1{'_test' if IS_TEST else ''}.txt","r") as f:
    while True:
        line = f.readline().strip()

        if not line:
            break

        # add if it exists
        occurrence_tracker.setdefault(line, 0)

        # increment counter
        occurrence_tracker[line] += 1

# convert to a list and sort by occurrences
items = list(occurrence_tracker.items())
items.sort(key = lambda kv: kv[1], reverse = True)

# initialise result
part1_result = 1
part2_result = 1

# multiply the values of the three numbers occurring most often
for item in items[:3]:
    part1_result *= int(item[0])

for item in items[-3:]:
    part2_result *= int(item[0])

print(f"Part 1 - {part1_result}")
print(f"Part 2 - {part2_result}")