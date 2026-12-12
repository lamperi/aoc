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
def add(p, d):     return (p[0] + d[0], p[1] + d[1])
def neigh4(p):     return ((p[0] + dy, p[1] + dx) for dy, dx in DIRS4)

def parse_grid(data: str) -> tuple[dict[tuple[int, int], str], int, int]:
    lines = data.splitlines()
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return grid, len(lines), len(lines[0])

def parse(data):
    maps = {}
    size = 0
    for section in data.split("\n\n\n"):
        title, recursive, mundane = section.split("\n\n")
        title = title.split()[1][1:-2]
        recursive = recursive.splitlines()
        size = len(recursive)
        mundane, _, _ = parse_grid(mundane)
        maps[title] = (recursive, mundane)
    return maps, size

def is_edge(Y, X, y0, x0, size, scaler):
    if Y == 0 and y0 == 0:
        return True
    elif X == 0 and x0 == 0:
        return True
    elif Y == size-1 and y0 == scaler-1:
        return True
    elif X == size-1 and x0 == scaler-1:
        return True
    return False

def next_neigh(Y0, X0, y0, x0, scaler):
    Y1, X1, y1, x1 = Y0, X0, y0, x0
    if y0 == 0:
        y1 = scaler-1
        Y1 = Y0 - 1
    elif y0 == scaler-1:
        y1 = 0
        Y1 = Y0 + 1
    if x0 == 0:
        x1 = scaler-1
        X1 = X0 - 1
    elif x0 == scaler-1:
        x1 = 0
        X1 = X0 + 1
    return Y1, X1, y1, x1

def merge_captured(size: int, captured: dict, expansions):
    # Captured: dict with (y,x), 0 <= y < size, 0 <= x < size
    # Each value is a dict with [(y0, x0)][(y1, x1)] pairs.
    scaler = size**expansions
    edge_points = [(scaler*Y+y0, scaler*X+x0) for (Y,X), starts in captured.items() for (y0, x0), ends in starts.items() if is_edge(Y, X, y0, x0, size, scaler)]
    distances = {}
    for p in edge_points:
        queue = [(0, p)]
        dist = {p: 0}
        distances[p] = dist
        visited = {p}
        while queue:
            #print(queue)
            total_d, p = heapq.heappop(queue)
            Y, y0 = divmod(p[0], scaler)
            X, x0 = divmod(p[1], scaler)
            for (y1, x1), d in captured[(Y, X)][(y0, x0)].items():
                # is edge?
                if is_edge(Y, X, y1, x1, size, scaler):
                    q = Y*scaler + y1, X*scaler + x1
                    dist[q] = min(dist.get(q, math.inf), total_d + d)
                    #print(f"Computed {p} to {d} as {dist[q]}")
                else:
                    Y1, X1, y2, x2, = next_neigh(Y, X, y1, x1, scaler)
                    assert not is_edge(Y1, X1, y2, x2, size, scaler)
                    is_new_start = captured[(Y1, X1)].get((y2, x2), None)
                    if not is_new_start:
                        continue
                    scaled = (Y1*scaler + y2, X1 * scaler + x2)
                    if scaled not in visited:
                        #print("moved between", (Y, X, y1, x1), "and", ( Y1, X1, y2, x2))
                        visited.add(scaled)
                        heapq.heappush(queue, (total_d + 1 + d, scaled))
    #print("MERGE", distances)
    return distances

def comp_mundane(mundane, size):
    distances = {}
    for y in range(size):
        for x in range(size):
            if y not in (0, size-1) and x not in (0, size-1):
                continue
            if mundane.get((y, x), "#") == "#":
                continue
            queue = deque([(y, x)])
            dist = {(y, x): 0}
            while queue:
                p = queue.popleft()
                for n in neigh4(p):
                    #print(p, n, mundane.get(n, "N/A"))
                    if mundane.get(n, "#") == "#":
                        continue
                    if n in dist:
                        continue
                    dist[n] = dist[p] + 1
                    queue.append(n)
            only_edges = {p: d for p, d in dist.items() if d > 0 and (p[0] in (0, size-1) or p[1] in (0, size-1))}
            #print(f"from {len(dist)} to {len(only_edges)}", dist)
            if only_edges:
                distances[(y,x)] = only_edges
    #print(current, list(distances.keys()))
    return distances

def recursive_descent(maps, size, precomp, current, expansions):
    assert expansions >= 0
    computed = precomp.get((current, expansions))
    if computed is not None:
        return computed
    captured = {}
    for y in range(size):
        for x in range(size):
            captured[(y,x)] = recursive_descent(maps, size, precomp, maps[current][0][y][x], expansions-1)
    merged = merge_captured(size, captured, expansions)
    precomp[(current, expansions)] = merged
    return merged

def part1(data):
    maps, size = parse(data)
    precomp = {}
    for title, (_, mundane) in maps.items():
        precomp[(title, 0)] = comp_mundane(mundane, size)
    rounds = 8
    
    map = recursive_descent(maps, size, precomp, 'T', rounds)
    found = math.inf
    for (y0, x0), ends in map.items():
        if x0 != 0:
            continue
        for (y1, x1), dist in ends.items():
            if x1 == size**(rounds+1)-1:
                print(f"From {y0},{x0} to {y1},{x1} is {dist}")
                found = min(found, dist)
    return found

def part2(data):
    parsed = parse(data)
    return

print(part1(test))
#print(part1(data))

#print(part2(test2))
#print(part2(data))