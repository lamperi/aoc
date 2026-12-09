from pathlib import Path
from collections import deque, Counter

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

TILES = "|-LJF7"

can_connect_from = {
    S: {"|", "L", "J"},
    E: {"-", "J", "7"},
    N: {"|", "F", "7"},
    W: {"-", "F", "L"},
}

can_connect_to = {
    negate(d): values for d, values in can_connect_from.items()
}

tile_outbounds = {
    t: {d for d, conn in can_connect_to.items() if t in conn}
    for t in TILES
}

tile_inbounds = {
    t: {d for d, conn in can_connect_from.items() if t in conn}
    for t in TILES
}

def compute_other_direction() -> dict:
    # if you enter t with d1, use d2 for next computation.
    other_direction = {} # (t, d1): d2
    for d1, ts1 in can_connect_from.items():
        for t1 in ts1:
            for d2, ts2 in can_connect_from.items():
                for t2 in ts2:
                    if d1 != d2 and t1 == t2:
                        assert (t1, d1) not in other_direction
                        other_direction[(t1, d1)] = negate(d2)
            assert (t1, d1) in other_direction
    return other_direction
    
other_direction = compute_other_direction()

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

def find_all_paths(grid):
    non_empty_spaces = {p for p, t in grid.items() if t != "." and t != "#"}
    enclosed_paths = []
    while non_empty_spaces:
        start = next(iter(non_empty_spaces))
        start_tile = grid[start]
        group = set((start,))
        queue = deque()
        ends = []
        for d in tile_outbounds[start_tile]:
            queue.append((start, d))
        while queue:
            p, d = queue.popleft()
            q = add(p, d)
            qt = grid[q]
            if qt == ".":
                ends.append((p, d))
            else:
                d2 = other_direction[(qt, d)]
                assert q not in group
                group.add(q)
                queue.append((q, d2))                
        assert len(ends) == 2
        enclosed_paths.append((group, ends))
        non_empty_spaces -= group
    return enclosed_paths

def find_unknown_spaces(grid):
    unknown_spaces = {p for p, t in grid.items() if t == "."}
    unknown_areas = []
    while unknown_spaces:
        start = next(iter(unknown_spaces))
        group = set((start,))
        queue = deque([start])
        while queue:
            p = queue.popleft()
            for n in neigh4(p):
                if n not in group and grid.get(n, "#") == ".":
                    group.add(n)
                    queue.append(n)
        unknown_spaces -= group
        unknown_areas.append(group)
    return unknown_areas

def complete_fill(grid, width, height):
    # Let's do more deterministic fillings before diving in.

    # Find all distinct paths. Each path should be defined by its two ends.
    enclosed_paths = find_all_paths(grid)
    # The two ends are a tuple of (coordinate, direction).
    all_paths = {}
    for _, p in enclosed_paths:
        all_paths[p[0]] = p[1]
        all_paths[p[1]] = p[0]
    
    # Find all unknown spaces. Each empty space is connected "." tiles.
    unknown_areas = find_unknown_spaces(grid)

    # Find all possible tiles per space.
    outs_by_unknown_areas = []
    for area in unknown_areas:
        outs = set()
        outs_by_unknown_areas.append(outs)
        for pos in area:
            need_connection_to = []
            assert grid[pos] == "."
            for d in DIRS4:
                q = add(pos, d)
                d2 = negate(d)
                if (q, d2) in all_paths:
                    need_connection_to.append(d)
                    outs.add((pos, d))
        assert len(outs) % 2 == 0
    #print(f"outs_by_unknown_areas {outs_by_unknown_areas}")
    
    # For each empty space, create legal ways to fill in the space.
    
    def recurse(tmp_grid, paths, index):
        if index >= len(unknown_areas):
            return tmp_grid
        area = unknown_areas[index]
        outs = outs_by_unknown_areas[index]
        for solved_tiles, new_paths in solve(paths, area, outs, index+1==len(unknown_areas)):
            new_grid = tmp_grid | solved_tiles
            s = recurse(new_grid, new_paths, index + 1)
            if s:
                return s
            
    return recurse(grid, all_paths, 0)

def solve(all_paths: dict, area: set, outs: set, last: bool):
    # Find all solutions. 
    # A valid solution:
    # - all unknown tiles are made into use.
    # - all paths are merged and updated to new ends.
    # - no loop is allowed unless the full grid is filled.
    start = next(iter(outs))
    pos, d = start
    queue = deque([(start, all_paths, [], (pos, negate(d)), {})])
    out_pos = Counter(p for p,_ in outs)
    while queue:
        start, all_paths, paths, (pos, incoming_dir), filled = queue.pop()
        for tile in can_connect_from[incoming_dir]:
            outgoing_dir = other_direction[(tile, incoming_dir)]
            if (end := (pos, outgoing_dir)) in outs:
                start_pair = add(*start), negate(start[1])
                end_pair = add(*end), negate(end[1])
                
                path_end1 = all_paths[start_pair]
                path_end2 = all_paths[end_pair]
                new_all_paths = all_paths.copy()
                del new_all_paths[start_pair]
                del new_all_paths[end_pair]
                new_all_paths[path_end1] = path_end2
                new_all_paths[path_end2] = path_end1
                if start_pair == path_end2 and end_pair == path_end1:
                    # Early loop!
                    if len(new_all_paths) > 2:
                        continue
                new_paths = paths + [(start, end)]
                outs_left = outs - {s for s, _ in new_paths} - {e for _,e in new_paths}
                if not outs_left:
                    new_filled = filled | {pos: tile}
                    if len(new_filled) == len(area):
                        if last:
                            assert len(new_all_paths) == 2
                        yield new_filled, new_all_paths
                    continue
                new_start = next(iter(outs_left))
                new_pos, new_d = new_start
                queue.append((new_start, new_all_paths, new_paths, (new_pos, negate(new_d)), filled | {pos: tile}))
            elif out_pos[pos] > (1 if pos == start[0] else 0):
                # Skip a position if we would block a way to an end.
                continue
            else:
                next_pos = add(pos, outgoing_dir)
                if next_pos not in area or next_pos in filled:
                    continue
                queue.append((start, all_paths, paths, (next_pos, outgoing_dir), filled | {pos: tile}))

def part1(data):
    grid, height, width = parse_grid(data)
    grid = deterministic_fill(grid, height, width)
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