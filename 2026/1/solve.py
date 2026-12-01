import os.path
from functools import cache, cached_property

INPUT = os.path.join(os.path.dirname(__file__), 'input.txt')
with open(INPUT) as f:
    data = f.read()
INPUT = os.path.join(os.path.dirname(__file__), 'test_input.txt')
with open(INPUT) as f:
    test = f.read()
    
def part1(data):

    nums = []
    for line in data.splitlines():
        if stripped := line.strip():
            i = int(stripped)
            nums.append(i)

    from collections import Counter

    c = Counter(nums)
    mc = c.most_common(3)
    s = 1
    for x, _ in mc:
        s *= x
    return s

def part2(data):
    nums = []
    for line in data.splitlines():
        if stripped := line.strip():
            i = int(stripped)
            nums.append(i)

    from collections import Counter

    c = Counter(nums)
    mc = c.most_common()
    mc = reversed(mc)
    s = 1
    cc = 0
    for x, _ in mc:
        s *= x
        cc += 1
        if cc == 3:
            break
    return s

print("JUIHUUU")
print(part1(test))
print(part1(data))
print(part2(test))
print(part2(data))