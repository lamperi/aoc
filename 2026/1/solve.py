import os.path
import math
import collections
import operator
import heapq

INPUT = os.path.join(os.path.dirname(__file__), 'input.txt')
with open(INPUT) as f:
    data = f.read()
INPUT = os.path.join(os.path.dirname(__file__), 'test_input.txt')
with open(INPUT) as f:
    test = f.read()
    
def parse(data: str) -> list[int]:
    return [int(line) for line in data.splitlines()]
    
def counter(nums: list[int]) -> list[tuple[int, int]]:
    freq = collections.Counter(nums)
    return list(freq.items())
    
def part1(data):
    nums = counter(parse(data))        
    values = heapq.nlargest(3, nums, key=operator.itemgetter(1))
    return math.prod([v for v, _ in values])

def part2(data):
    nums = counter(parse(data))        
    values = heapq.nsmallest(3, nums, key=operator.itemgetter(1))
    return math.prod([v for v, _ in values])

print(part1(test))
print(part1(data))
print(part2(test))
print(part2(data))