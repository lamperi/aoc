from pathlib import Path

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

N, E, S, W = (-1, 0), (0, 1), (1, 0), (0, -1)
DIRS4 = (N, E, S, W)

def add(p, d):     return (p[0] + d[0], p[1] + d[1])
def neigh4(p):     return ((p[0] + dy, p[1] + dx) for dy, dx in DIRS4)
def negate(d):     return (-d[0], -d[1])

def parse_grid(data: str) -> tuple[dict[tuple[int, int], str], int, int]:
    lines = data.splitlines()
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return grid, len(lines), len(lines[0])

def print_grid(grid: dict[tuple[int, int], str], default="."):
    ys, xs = [y for y, _ in grid], [x for _, x in grid]
    for y in range(min(ys), max(ys) + 1):
        print("".join(grid.get((y, x), default) for x in range(min(xs), max(xs) + 1)))

def count_cost(grid, allow_empty=True):
    c = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    total_time = 0
    for (y, x), t in grid.items():
        if t == ".":
            assert allow_empty
        elif t == "#":
            continue
        else:
            total_time += c[t] * (1 + y + x*1000)
    return total_time

can_connect_from = {
    S: {"|", "L", "J"},
    E: {"-", "J", "7"},
    N: {"|", "F", "7"},
    W: {"-", "F", "L"},
}
can_connect_to = {
    N: {"|", "L", "J"},
    W: {"-", "J", "7"},
    S: {"|", "F", "7"},
    E: {"-", "F", "L"},
}


def deterministic_fill(grid, height, width):
    while True:
        found_more = False
        for y in range(height):
            for x in range(width):
                p = (y, x)
                if grid[p] != ".":
                    continue
                open = []
                must = []
                for d in DIRS4:
                    q = add(p, d)
                    if q in grid and grid[q] == ".":
                        open.append(d)
                    elif q in grid and grid[q] in can_connect_from[d]:
                        must.append(d)
                a = open + must
                if len(must) == 2:
                    found_more = True
                    fill_t = can_connect_to[must[0]] & can_connect_to[must[1]]
                    #print(f"Location {p} can open={open} and must={must} and this resolves to {fill_t}")
                    assert len(fill_t) == 1
                    grid[p] = next(iter(fill_t))
                elif len(a) == 2:
                    found_more = True
                    fill_t = can_connect_to[a[0]] & can_connect_to[a[1]]
                    #print(f"Location {p} can open={open} and must={must} and this resolves to {fill_t}")
                    assert len(fill_t) == 1
                    grid[p] = next(iter(fill_t))
        if not found_more:
            break
    return grid

def complete_fill(grid, width, height):
    return grid

def part1(data):
    grid, height, width = parse_grid(data)
    grid = deterministic_fill(grid, height, width)
    #print_grid(grid)
    cost = count_cost(grid)
    return cost

def part2(data):
    grid, height, width = parse_grid(data)
    grid = deterministic_fill(grid, height, width)
    grid = complete_fill(grid, height, width)
    cost = count_cost(grid)
    return cost


print(part1(test))
print(part1(test2))
print(part1(data))

print(part2(test))
print(part2(test2))
print(part2(data))