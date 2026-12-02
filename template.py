from pathlib import Path
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import combinations, pairwise, permutations, product
import heapq
import math
import re

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

def ints(s: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", s)]

def uints(s: str) -> list[int]:
    # Use for ranges like "11-22" so "-" isn't parsed as a negative sign.
    return [int(x) for x in re.findall(r"\d+", s)]

def parse(data):
    return data.splitlines()

def part1(data):
    parsed = parse(data)
    return

def part2(data):
    parsed = parse(data)
    return

print(part1(test))
print(part1(data))

print(part2(test2))
print(part2(data))