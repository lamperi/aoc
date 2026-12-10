from pathlib import Path
from collections import deque
import heapq
import math

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""

DIRS4 = ((-1, 0), (0, 1), (1, 0), (0, -1))  # N, E, S, W

def add(p, d):     return (p[0] + d[0], p[1] + d[1])
def neigh4(p):     return ((p[0] + dy, p[1] + dx) for dy, dx in DIRS4)

def parse_grid(data: str) -> tuple[dict[tuple[int, int], str], int, int]:
    lines = data.splitlines()
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return grid, len(lines), len(lines[0])

def parse_grids(data: str):
    grids = []
    for grid in data.split("\n\n"):
        grids.append(parse_grid(grid)[0])
    return grids

def neighbors(positions, grid):
    for dir in DIRS4:
        next_positions = []
        for pos in positions:
            next_pos = add(pos, dir)
            next_positions.append(next_pos if grid[next_pos] != "#" else pos)
        yield tuple(next_positions)

def distance_to_goal(grid):
    goals = [p for p,t in grid.items() if t == "S"]
    distances = {g: 0 for g in goals}
    queue = deque(goals)
    while queue:
        pos = queue.popleft()
        for nb in neigh4(pos):
            if nb in distances:
                continue
            if grid[nb] == "#":
                continue
            else:
                queue.append((nb))
                distances[nb] = distances[pos] + 1
    return distances

def cost(positions, costs):
    return sum(costs[p] for p in positions)

def solve_simultaneous(grid):
    robots = tuple(p for p,t in grid.items() if t == "@")
    costs = distance_to_goal(grid)
    
    priority_queue = [(0, robots, 0)]
    best_distance = {robots: 0}
    while priority_queue:
        _, positions, dist = heapq.heappop(priority_queue)
        if dist > best_distance[positions]:
            continue
        if all(grid[p] == "S" for p in positions):
            return dist
        next_dist = dist+1
        for nb in neighbors(positions, grid):
            if next_dist >= best_distance.get(nb, math.inf):
                continue
            # Updated heuristics from average cost to max cost.
            heapq.heappush(priority_queue, (next_dist + max(costs[p] for p in nb), nb, next_dist))
            best_distance[nb] = next_dist

def part1(data):
    grids = parse_grids(data)
    total = 1
    for grid in grids:
        robots = tuple(p for p,t in grid.items() if t == "@")
        costs = distance_to_goal(grid)
        total *= sum(costs[r] for r in robots)
    return total

def part2(data):
    grids = parse_grids(data)
    total = 1
    for grid in grids:
        num = solve_simultaneous(grid)
        total *= num
    return total

assert part1(test) == 48384
print(part1(data))

assert part2(test) == 11424
print(part2(data))
