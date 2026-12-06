from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""

def parse(data):
    graph = defaultdict(set)
    for line in data.splitlines():
        u, conns = line.split("-")
        for v in conns.split(","):
            graph[u].add(v)
            graph[v].add(u)
            
    return graph

def part1(data):
    graph = parse(data)
    corner = next(corner for corner, conns in graph.items() if len(conns) == 2)
    conn = next(iter(graph[corner]))
    rows = build_from_corner_and_conn(graph, corner, conn)
    return rows[len(rows)//2][len(rows[0])//2]


def build_from_corner_and_conn(graph, corner, conn):
    used = set([corner, conn])
    row = [corner, conn]
    width = 0
    # top row, find next until a corner
    while len(graph[row[-1]]) == 3: # Is side, not corner
        for s in graph[row[-1]]:
            if s not in used and len(graph[s]) <= 3:
                row.append(s)
                used.add(s)
    width = len(row)
    rows = [row]
    row = []
    # Build grid downwards
    while len(used) < len(graph):
        for x in range(width):
            for s in graph[rows[-1][x]]:
                if s in used:
                    continue
                row.append(s)
                used.add(s)
        rows.append(row)
        row = []
    return rows

def part2(data, is_test=False):
    if is_test:
        want_in = {
            1: (11,20),
            2: (10,22),
            3: (12,20),
        }
        want_out = 7
    else:
        want_in = {
            1: (47,30),
            2: (29,59),
            3: (56,35),
        }
        want_out = 2026
    graph = parse(data)
    for corner, conns in graph.items():
        if len(conns) != 2:
            continue
        for conn in conns:
            rows = build_from_corner_and_conn(graph, corner, conn)
            
            wants = []
            out_coord = None
            for y, row in enumerate(rows):
                for x, c in enumerate(row):
                    if int(c) in want_in.keys():
                        wants.append((int(c), (y, x)))
                    elif int(c) == want_out:
                        out_coord = (y, x)

            offsets = {(want_in[id][0] - p[0], want_in[id][1] - p[1])
                    for id, p in wants}
            if len(offsets) == 1:
                yd,xd = next(iter(offsets))
                return f"{out_coord[0]+yd},{out_coord[1]+xd}"

print(part1(test))
print(part1(data))

print(part2(test, is_test=True))
print(part2(data))