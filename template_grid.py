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

DIRS4 = ((-1, 0), (0, 1), (1, 0), (0, -1))  # N, E, S, W
DIRS8 = tuple((dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
DIR_CHAR = {"^": (-1, 0), ">": (0, 1), "v": (1, 0), "<": (0, -1)}

def turn_right(d): return (d[1], -d[0])
def turn_left(d):  return (-d[1], d[0])
def add(p, d):     return (p[0] + d[0], p[1] + d[1])
def neigh4(p):     return ((p[0] + dy, p[1] + dx) for dy, dx in DIRS4)
def neigh8(p):     return ((p[0] + dy, p[1] + dx) for dy, dx in DIRS8)

def parse_grid(data: str) -> tuple[dict[tuple[int, int], str], int, int]:
    lines = data.splitlines()
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return grid, len(lines), len(lines[0])

def print_grid(grid: dict[tuple[int, int], str], default="."):
    ys, xs = [y for y, _ in grid], [x for _, x in grid]
    for y in range(min(ys), max(ys) + 1):
        print("".join(grid.get((y, x), default) for x in range(min(xs), max(xs) + 1)))

def part1(data):
    grid, height, width = parse_grid(data)
    return

def part2(data):
    grid, height, width = parse_grid(data)
    return

if test:
    print(part1(test))
print(part1(data))

if test2:
    print(part2(test2))
print(part2(data))