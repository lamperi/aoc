from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

def distance(current_index, index):
    if index > current_index:
        return index - current_index
    else:
        return index - current_index + 6

def color_index(target_color):
    ORDER = "roygbv"
    return ORDER.index(target_color)

def part1(data):
    current_index = 0
    total_distance = 0
    for waypoint in data.strip():
        index = color_index(waypoint)
        total_distance += distance(current_index, index)
        current_index = index
    return total_distance

print(part1(test))
print(part1(data))

def part2(data):
    current_index = 0
    total_distance = 0
    counter = Counter(color_index(c) for c in data.strip())
    unused_index = set(counter.keys())
    while unused_index:
        dist, index = max(
            (distance(current_index, index), index) for index in unused_index)
        unused_index.remove(index)
        num = counter[index]
        current_index = index
        total_distance += dist
        total_distance += 6 * (num - 1)
    return total_distance

# Override test for part 2.
test = """"""

print(part2(test2))
print(part2(data))