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

def parse(data):
    return data.splitlines()

def run_program(instructions, acc):
    return acc

def part1(data):
    instructions = parse(data)
    acc = 2026
    for inst in instructions:
        if "if" in inst:
            inst += " else acc"
        inst = inst[5:]
        acc = eval(inst, {}, {"acc": acc})
    return acc

def maybe_interval(lo, hi, a, b):
    lo, hi = max(lo, a), min(hi, b)
    return [(lo, hi)] if lo < hi else []

def run_program_reversed(instructions):
    values = [(2026, 2027)]
    for inst in instructions:
        expr, _, cond = inst.partition(" if ")
        match expr.split():
            case ("acc", "=", "acc", "+", x):
                x = int(x)
                solve = lambda t_: (t_[0] - x, t_[1] - x)
            case ("acc", "=", x, "-", "acc"):
                x = int(x)
                solve = lambda t_: (x - t_[1] + 1, x - t_[0] + 1)
        
        match cond.split():
            case ("acc", "<", y):
                y = int(y)
                clip1, clip2 = (y, math.inf), (-math.inf, y)
            case ("acc", ">", y):
                y = int(y)
                clip1, clip2 = (-math.inf, y + 1), (y + 1, math.inf)
            case (): # No if
                clip1, clip2 = (math.inf, -math.inf), (-math.inf, math.inf)
        new_values = []
        for interval in values:
            new_values.extend(maybe_interval(*interval, *clip1))
            new_values.extend(maybe_interval(*solve(interval), *clip2))
        values = merge_intervals(new_values)
    return sum(hi - lo for lo, hi in values)

def merge_intervals(intervals):
    intervals.sort()
    merged = [list(intervals[0])]
    for lo, hi in intervals[1:]:
        if lo <= merged[-1][1]:
            merged[-1][1] = max(hi, merged[-1][1])
        else:
            merged.append([lo, hi])
    return [tuple(m) for m in merged]

def part2(data):
    instructions = parse(data)
    instructions = reversed(instructions)
    return run_program_reversed(instructions)

print(part1(test))
print(part1(data))

print(part2(test2))
print(part2(data))