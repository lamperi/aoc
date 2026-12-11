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
    for inst in instructions:
        if "if" in inst:
            inst += " else acc"
        inst = inst[5:]
        acc = eval(inst, {}, {"acc": acc})
    return acc

def part1(data):
    instructions = parse(data)
    acc = 2026
    return run_program(instructions, acc)

def run_program_reversed(instructions):
    values = [(2026, 2027)]
    i = 0
    for inst in instructions:
        i += 1
        match inst.split():
            case ("acc", "=", "acc", "+", x):
                x = int(x)
                values = [(lo - x, hi - x) for lo, hi in values]
            case ("acc", "=", x, "-", "acc"):
                x = int(x)
                values = [(x - hi + 1, x - lo + 1) for lo, hi in values]
            case ("acc", "=", "acc", "+", x, "if", "acc", c, y):
                x = int(x)
                y = int(y)
                new_values = []
                for lo, hi in values:
                    j = len(new_values)
                    if c == "<":
                        if y < hi:
                            new_values.append((max(lo, y), hi))
                        if y + x > lo:
                            new_values.append((lo - x, min(y + x, hi) - x))
                    else: # c == ">"
                        if y >= lo:
                            new_values.append((lo, min(y + 1, hi)))
                        if y + x + 1 < hi:
                            new_values.append((max(lo, y + x + 1) - x, hi - x))
                values = merge_intervals(new_values)
            case ("acc", "=", x, "-", "acc", "if", "acc", c, y):
                x = int(x)
                y = int(y)
                new_values = []
                for lo, hi in values:
                    j = len(new_values)
                    if c == "<":
                        if y < hi:
                            new_values.append((max(lo, y), hi))
                        if x - y + 1 < hi:
                            new_values.append((x - hi + 1, x - max(lo, x - y + 1) + 1))
                    else: # c == ">"
                        if y >= lo:
                            new_values.append((lo, min(y + 1, hi)))
                        if x - y > lo:
                            new_values.append((x - min(hi, x - y) + 1, x - lo + 1))
                values = merge_intervals(new_values)
            case _:
                assert False
    total = 0
    for lo, hi in values:
        total += hi - lo
    return total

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