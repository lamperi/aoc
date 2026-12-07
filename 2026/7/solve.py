from pathlib import Path
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import combinations, pairwise, permutations, product
import heapq
import math
import re
import numpy as np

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
    ats = []
    froms = []
    betweens = []
    for line in data.splitlines():
        match line.split():
            case (X, "is", "at", C):
                x,y = C.split(",")
                ats.append((X, int(x), int(y)))
            case (X, "is", C, "from", Y):
                x,y = C.split(",")
                froms.append((X, Y, int(x), int(y)))
            case (X, "is", "between", Y, "and", Z):
                betweens.append((X, Y, Z))
            case _:
                assert False, line
    return ats, froms, betweens
                

def part1(data):
    locations = {}
    ats, froms, betweens = parse(data)
    for X, x, y in ats:
        locations[X] = (x, y)
    
    while "SHOVEL" not in locations:

        for i, (X, Y, x, y) in enumerate(froms):
            if Y not in locations:
                continue
            bx, by = locations[Y]
            locations[X] = bx + x, by + y
            del froms[i]
            break

        for j, (X, Y, Z) in enumerate(betweens):
            if Y not in locations or Z not in locations:
                continue
            ax, ay = locations[Y]
            bx, by = locations[Z]
            locations[X] = (ax+bx) // 2, (ay+by) // 2
            del betweens[j]
            break

    x, y = locations["SHOVEL"]
    return f"{int(x)},{int(y)}"

def part2(data):
    ats, froms, betweens = parse(data)
    vars = set()
    for X, _, _ in ats:
        vars.add(X)
    for X, Y, _, _ in froms:
        vars.add(X)
        vars.add(Y)
    for X, Y, Z in betweens:
        vars.add(X)
        vars.add(Y)
        vars.add(Z)
    vars_index = {v: i for i, v in enumerate(vars)}
    
    height = (len(ats) + len(froms) + len(betweens))
    width = len(vars)
    Ax = np.zeros((height, width), dtype=int)
    bx = np.zeros(height, dtype=int)
    Ay = np.zeros((height, width), dtype=int)
    by = np.zeros(height, dtype=int)
    rule = 0
    for X, x, y in ats:
        Ax[rule, vars_index[X]] = 1
        bx[rule] = x
        Ay[rule, vars_index[X]] = 1
        by[rule] = y
        rule += 1
    for X, Y, x, y in froms:
        Ax[rule, vars_index[X]] = 1
        Ax[rule, vars_index[Y]] = -1
        bx[rule] = x
        Ay[rule, vars_index[X]] = 1
        Ay[rule, vars_index[Y]] = -1
        by[rule] = y
        rule += 1
    for X, Y, Z in betweens:
        Ax[rule, vars_index[X]] = -2
        Ax[rule, vars_index[Y]] = 1
        Ax[rule, vars_index[Z]] = 1
        Ay[rule, vars_index[X]] = -2
        Ay[rule, vars_index[Y]] = 1
        Ay[rule, vars_index[Z]] = 1
        rule += 1
    
    x, _, _, _ = np.linalg.lstsq(Ax, bx)
    y, _, _, _ = np.linalg.lstsq(Ay, by)
    xspot = vars_index["X"]
    x, y = x[xspot], y[xspot]
    return f"{round(x)},{round(y)}"

def solve_the_hard_way():
    ats, froms, betweens = parse(data)
    locations = {}

    for X, x, y in ats:
        locations[X] = (x, y)
    
    while "X" not in locations:
        print(len(froms), len(betweens))
        for i, (X, Y, x, y) in enumerate(froms):
            if X in locations and Y not in locations:
                bx, by = locations[X]
                locations[Y] = bx - x, by - y
            elif X not in locations and Y in locations:
                bx, by = locations[Y]
                locations[X] = bx + x, by + y
            elif X in locations and Y in locations:
                assert False
            else:
                continue
            del froms[i]
            break

        for j, (X, Y, Z) in enumerate(betweens):
            if len(betweens) == 295:
                if X in locations or Y in locations or Z in locations:
                    print(j, X, Y, Z)
            if X not in locations and Y in locations and Z in locations:
                ax, ay = locations[Y]
                bx, by = locations[Z]
                locations[X] = (ax+bx) // 2, (ay+by) // 2
            elif X in locations and Y not in locations and Z in locations:
                ax, ay = locations[X]
                bx, by = locations[Z]
                vx, vy = bx-ax, by-ay
                locations[Y] = ax + vx, ay + vy
            elif X in locations and Y in locations and Z not in locations:
                ax, ay = locations[X]
                bx, by = locations[Y]
                vx, vy = bx-ax, by-ay
                locations[Z] = ax + vx, ay + vy
            else:
                continue
            del betweens[j]
            break
        if len(froms) == 201 and len(betweens) == 295:
            break
    return locations["X"]

print(part1(test))
print(part1(data))

print(part2(data))