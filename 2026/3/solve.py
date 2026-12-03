from pathlib import Path
from itertools import combinations

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

def parse_grid(data: str) -> tuple[dict[tuple[int, int], str], int, int]:
    lines = data.splitlines()
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return grid, len(lines), len(lines[0])

def part1(data):
    grid, height, _ = parse_grid(data)
    trees = {(y, x) for (y, x), c in grid.items() if c == "#"}
    
    squares = 0
    for y1 in range(height):
        line_trees = [x for (y, x) in trees if y1 == y]
        for (x1, x2) in combinations(line_trees, 2):
            y2 = y1 + max([x2, x1]) - min([x2, x1])
            if (y2,x1) in trees and (y2,x2) in trees:
                squares += 1
    
    return squares

def part2(data):
    grid, _, _ = parse_grid(data)
    trees = {(y, x) for (y, x), c in grid.items() if c == "#"}
    
    seen = set()
    bad = set()
    for (t1, t2) in combinations(trees, 2):
        (y1, x1), (y2, x2) = t1, t2
        for yd in ((y2 - y1), (y1 - y2)):
            for xd in ((x2 - x1), (x1 - x2)):
                t3 = (y3, x3) = y1 + xd, x1 + yd
                t4 = (y4, x4) = y2 + xd, x2 + yd
                if t3 in trees and t4 in trees:
                    if t3 == t4:
                        assert False
                    if t3 in (t1, t2) or t4 in (t1, t2):
                        continue
                    straight = y1 == y2 or x1 == x2
                    if not straight:
                        diamond =  False
                        my = max([y1,y2,y3,y4])
                        mx1 = max([x1,x2,x3,x4])
                        mx2 = min([x1,x2,x3,x4])
                        for (y, x) in (t1, t2, t3, t4):
                            if y == my and (x == mx1 or x == mx2):
                                diamond = True
                                break
                        if diamond:
                            continue

                    key = tuple(sorted((t1, t2, t3, t4)))
                    seen.add(key)

    seen -= bad
    return len(seen)

if test:
    print(part1(test))
print(part1(data))

if test2:
    print(part2(test2))
print(part2(data))