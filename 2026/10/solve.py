from pathlib import Path
from collections import deque
import heapq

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
        grids.append(parse_grid(grid))
    return grids


def solve_grid(grid, height, width):
    robots = [p for p,t in grid.items() if t == "@"]
    total_instructions = 0
    for robot in robots:
        queue = deque([(robot, 0)])
        visited = set([robot])
        while queue:
            pos, dist = queue.popleft()
            for nb in neigh4(pos):
                if nb in visited:
                    continue
                t = grid[nb]
                if t == "#":
                    continue
                elif t == "S":
                    total_instructions += dist+1
                    queue.clear()
                    break
                elif t == "." or t == "@":
                    queue.append((nb, dist+1))
                    visited.add(nb)
    return total_instructions

def neighbors(positions, grid):
    for dir in DIRS4:
        next_positions = []
        for pos in positions:
            next_pos = add(pos, dir)
            next_positions.append(next_pos if grid[next_pos] != "#" else pos)
        yield tuple(next_positions)

def distance_to_goal(grid):
    goals = [p for p,t in grid.items() if t == "S"]
    distances = {}
    for goal in goals:
        distances[goal] = 0
        queue = deque([(goal, 0)])
        while queue:
            pos, dist = queue.popleft()
            for nb in neigh4(pos):
                if nb in distances:
                    continue
                if grid[nb] == "#":
                    continue
                else:
                    queue.append((nb, dist+1))
                    distances[nb] = dist+1
    return distances

def cost(positions, costs):
    return sum(costs[p] for p in positions)

def solve_grid_part2(grid, height, width):
    robots = tuple(p for p,t in grid.items() if t == "@")
    costs = distance_to_goal(grid)
    
    priority_queue = [(0, robots, 0)]
    visited = set([robots])
    while priority_queue:
        _, positions, dist = heapq.heappop(priority_queue)
        for nb in neighbors(positions, grid):
            if nb in visited:
                continue
            if all(grid[p] == "S" for p in nb):
                return dist+1
            else:
                # Give penalty to current distances * number of robots.
                # Otherwise prioritize the cost from the location to the goal.
                heapq.heappush(priority_queue, (len(robots) * dist + cost(nb, costs), nb, dist+1))
                visited.add(nb)

def part1(data):
    grids = parse_grids(data)
    total = 1
    for grid, height, width in grids:
        num = solve_grid(grid, height, width)
        total *= num
    return total

def part2(data):
    grids = parse_grids(data)
    total = 1
    for grid, height, width in grids:
        num = solve_grid_part2(grid, height, width)
        total *= num
    return total

assert part1(test) == 48384
print(part1(data))

assert part2(test) == 11424
print(part2(data))
