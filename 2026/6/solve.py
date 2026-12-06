from pathlib import Path

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""

def print_square(pos):
    max_y = max(y for y,x in pos.keys())
    max_x = max(x for y,x in pos.keys())
    for y in range(max_y+1):
        for x in range(max_x+1):
            id = pos.get((y,x), "XXX")
            pad = "--" if x > 0 else ""
            print(f"{pad}{id:^5}", end="")
        print()

def parse(data):
    graph = {}
    for line in data.splitlines():
        id, conns = line.split("-")
        conns = conns.split(",")
        graph[id] = set(conns)
    nodes = []
    for id, c in graph.items():
        for p in c:
            nodes.append(p)
    for n in nodes:
        graph.setdefault(n, set())
    for id, c in graph.items():
        for p in c:
            graph[p].add(id)

    corners = []
    sides = []
    center = []
    for id, c in graph.items():
        if len(c) == 2:
            corners.append(id)
        elif len(c) == 3:
            sides.append(id)
        else:
            assert len(c) == 4
            center.append(id)
            
    return graph, corners, sides, center

def part1(data):
    graph, corners, sides, center = parse(data)
    corner = corners[0]
    conn = next(iter(graph[corner]))
    pos = build_from_corner_and_conn(graph, corners, sides, center, corner, conn)
    max_y = max(y for y,_ in pos.keys())
    max_x = max(x for _,x in pos.keys())
    return pos[(max_y/2, max_x/2)]


def build_from_corner_and_conn(graph, corners, sides, center, corner, conn):
    pos = {}
    current = conn
    used = set([corner, conn])
    pos[(0,0)] = corner
    pos[(0,1)] = conn
    y = 0
    x = 2
    width = 0
    while len(used) < len(graph):
        current_pos = (y,x)
        for s in graph[current]:
            if s in used:
                continue
            if y == 0:
                if s in sides:
                    x += 1
                    current = s
                elif s in corners:
                    width = x + 1
                    y += 1
                    x = 0
                    current = pos[(y-1, x)]
                else:
                    continue
                pos[current_pos] = s
                used.add(s)
                break
            else:
                if pos[(y-1, x)] not in graph[s]:
                    continue
                pos[(y,x)] = s
                current = s
                used.add(s)
                if s in center:
                    x += 1
                elif s in corners or s in sides:
                    x += 1
                    if x == width:
                        y += 1
                        x = 0
                        current = pos[(y-1, x)]
                else:
                    assert False
                break
        else:
            assert False
    return pos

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
    graph, corners, sides, center = parse(data)
    for corner in corners:
        for conn in graph[corner]:
            pos = build_from_corner_and_conn(graph, corners, sides, center, corner, conn)
            
            wants = []
            out_coord = None
            for p,id in pos.items():
                if int(id) in want_in.keys():
                    wants.append((int(id), p))
                elif int(id) == want_out:
                    out_coord = p

            id, p = wants[0]
            yd = want_in[id][0] - p[0]
            xd = want_in[id][1] - p[1]
            if all(want_in[id][0] == p[0]+yd and want_in[id][1] == p[1]+xd
                    for id, p in wants[1:]):
                return f"{out_coord[0]+yd},{out_coord[1]+xd}"

print(part1(test))
print(part1(data))

print(part2(test, is_test=True))
print(part2(data))