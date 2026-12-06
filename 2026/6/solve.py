from pathlib import Path
from collections import defaultdict, deque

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
    visited = set(corner for corner, conns in graph.items() if len(conns) == 2)
    q = deque(((c, 0) for c in visited))
    while q:
        n, d = q.popleft()
        for nb in graph[n]:
            if nb not in visited:
                visited.add(nb)
                q.append((nb, d+1))
    return int(n)

def part2(data, is_test=False):
    if is_test:
        want_in = {
            "1": (11,20),
            "2": (10,22),
            "3": (12,20),
        }
        want_out = "7"
    else:
        want_in = {
            "1": (47,30),
            "2": (29,59),
            "3": (56,35),
        }
        want_out = "2026"
    graph = parse(data)
    
    distances = {}
    adj = {}
    corners = set(corner for corner, conns in graph.items() if len(conns) == 2)
    for start in corners:
        visited = set([start])
        q = deque(((c, 0) for c in visited))
        dist = {start: 0}
        while q:
            n, d = q.popleft()
            dist[n] = d
            for nb in graph[n]:
                if nb not in visited:
                    visited.add(nb)
                    q.append((nb, d+1))
        distances[start] = dist
        adj[start] = corners - set((start, n))
 
    for start in corners:
        d1 = distances[start]
        for a in adj[start]:
            d2 = distances[a]
            width = d1[a]
            wants = []
            for u in want_in.keys():
                y = (d1[u] + d2[u] - width)//2
                x = (d1[u] - d2[u] + width)//2
                wants.append((u, (y, x)))
            offsets = {
                (want_in[id][0] - y, want_in[id][1] - x)
                for id, (y, x) in wants}
            if len(offsets) == 1:
                y = (d1[want_out] + d2[want_out] - width)//2
                x = (d1[want_out] - d2[want_out] + width)//2
                yd,xd = next(iter(offsets))
                return f"{y+yd},{x+xd}"

print(part1(test))
print(part1(data))

print(part2(test, is_test=True))
print(part2(data))