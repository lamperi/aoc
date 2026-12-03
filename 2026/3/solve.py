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
    for (t1, t2) in combinations(trees, 2):
        (y1, x1), (y2, x2) = t1, t2
        for (yd, xd) in (((y2 - y1), (x1 - x2)), ((y1 - y2), (x2 - x1))):
            t3 = y1 + xd, x1 + yd
            t4 = y2 + xd, x2 + yd
            if t3 in trees and t4 in trees:
                key = tuple(sorted((t1, t2, t3, t4)))
                seen.add(key)

    return len(seen)

if test:
    print(part1(test))
print(part1(data))

if test2:
    print(part2(test2))
print(part2(data))