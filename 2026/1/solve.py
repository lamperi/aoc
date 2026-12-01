import os.path

INPUT = os.path.join(os.path.dirname(__file__), 'input.txt')
with open(INPUT) as f:
    data = f.read()
INPUT = os.path.join(os.path.dirname(__file__), 'test_input.txt')
with open(INPUT) as f:
    test = f.read()
    
def parse(data: str) -> list[int]:
    nums = []
    for line in data.splitlines():
        nums.append(int(line))
    return nums
    
def counter(nums: list[int]) -> list[tuple[int, int]]:
    # implemented also by collections.Counter
    # Returns tuples of (value, number instance)
    freq = {}
    for n in nums:
        freq.setdefault(n, 0)
        freq[n] += 1
    return list(freq.items())
    
def part1(data):
    nums = parse(data)
    freqs = counter(nums)
    most_common = sorted(freqs, key = lambda v_c: v_c[1])
    prod = 1
    for v, _ in most_common[:3]:
        prod *= v
    return prod

def part2(data):
    nums = parse(data)
    freqs = counter(nums)
    least_common = sorted(freqs, key = lambda v_c: -v_c[1])
    prod = 1
    for v, _ in least_common[:3]:
        prod *= v
    return prod

print(part1(test))
print(part1(data))
print(part2(test))
print(part2(data))