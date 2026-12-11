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
        locals={"acc": acc}
        if "if" in inst:
            inst += " else acc"
        inst = inst[5:]
        acc = eval(inst, {}, locals)
    return acc

def part1(data):
    instructions = parse(data)
    acc = 2026
    return run_program(instructions, acc)

def run_program_reversed(instructions):
    op = {
        "<": lambda x, y: x < y,
        ">": lambda x, y: x > y,
    }
    values = [(2026, 2027)]
    i = 0
    for inst in instructions:
        i += 1
        print(i, values, inst)
        match inst.split():
            case ("acc", "=", "acc", "+", x):
                x = int(x)
                # a1 = a0 + x
                # ao = a1 - x
                values = {(lo - x, hi - x) for lo, hi in values}
            case ("acc", "=", x, "-", "acc"):
                x = int(x)
                # a1 = x - a0
                # a0 = x - a1
                values = {(x - hi, x - lo) for lo, hi in values}
            case ("acc", "=", "acc", "+", x, "if", "acc", c, y):
                x = int(x)
                y = int(y)
                new_values = []
                for lo, hi in values:
                    if c == "<":
                        if y < hi:
                            new_values.append((max(lo, y), hi))
                        if y - x > lo: 
                            new_values.append((lo - x, min(y - x, hi) - x))
                    else: # c == ">"
                        if y > lo:
                            new_values.append((lo, min(y + 1, hi)))
                            print("foo", lo, y, hi, new_values[-1])
                        if y - x + 1 < hi:
                            new_values.append((max(lo, y - x + 1) - x, hi - x))
                            print("bar", lo, y, x, hi, new_values[-1])
                merged = merge_intervals(new_values)
                print(f"{values=}, {new_values=}, {merged=}")
                for lo, hi in merged:
                    for v in range(lo, hi):
                        ans = v + x if op[c](v, y) else v
                        assert any(l <= ans < h for l, h in values), (inst, v, ans)
                values = merged
            case ("acc", "=", x, "-", "acc", "if", "acc", c, y):
                x = int(x)
                y = int(y)
                new_values = []
                for lo, hi in values:
                    if c == "<":
                        if y < hi:
                            new_values.append((max(lo, y), hi))
                            
                        if x - y + 1 < hi:
                            new_values.append((x - hi + 1, x - max(lo, x - y + 1) + 1))
                    else: # c == ">"
                        if y < lo:
                            new_values.append((lo, min(y + 1, hi)))
                        if x - y > lo:
                            new_values.append((x - max(hi, x - y + 1), x - lo))
                merged = merge_intervals(new_values)
                print(f"{values=}, {new_values=}, {merged=}")
                for lo, hi in merged:
                    for v in range(lo, hi):
                        ans = x - v if op[c](v, y) else v
                        assert any(l <= ans < h for l, h in values), (inst, v, ans)
                values = merged
            case _:
                assert False
    total = 0
    for lo, hi in values:
        total += hi - lo
    print(values)
    return total

def merge_intervals(intervals):
    intervals.sort()
    for lo, hi in intervals:
        assert lo < hi
    merged = [list(intervals[0])]
    for lo, hi in intervals[1:]:
        if lo <= merged[-1][1]:
            merged[-1][1] = max(hi, merged[-1][1])
        else:
            merged.append([lo, hi])
    if len(merged) < len(intervals):
        print("Merged", intervals, "to", merged)
    for lo, hi in merged:
        assert lo < hi
    return merged

def part2(data):
    instructions = parse(data)
    instructions = reversed(instructions)
    return run_program_reversed(instructions)

print(part1(test))
print(part1(data))

print(part2(test2))
print(part2(data))