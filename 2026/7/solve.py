from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test


def parse(data):
    ats = []
    froms = []
    betweens = []
    for line in data.splitlines():
        match line.split():
            case (X, "is", "at", C):
                x,y = C.split(",")
                ats.append((X, int(x), int(y)))
            case (X, "is", C, "from", Y):
                x,y = C.split(",")
                froms.append((X, Y, int(x), int(y)))
            case (X, "is", "between", Y, "and", Z):
                betweens.append((X, Y, Z))
            case _:
                assert False, line
    return ats, froms, betweens
                

def part1(data):
    locations = {}
    ats, froms, betweens = parse(data)
    for X, x, y in ats:
        locations[X] = (x, y)
    
    while "SHOVEL" not in locations:

        for i, (X, Y, x, y) in enumerate(froms):
            if Y not in locations:
                continue
            bx, by = locations[Y]
            locations[X] = bx + x, by + y
            del froms[i]
            break

        for j, (X, Y, Z) in enumerate(betweens):
            if Y not in locations or Z not in locations:
                continue
            ax, ay = locations[Y]
            bx, by = locations[Z]
            locations[X] = (ax+bx) // 2, (ay+by) // 2
            del betweens[j]
            break

    x, y = locations["SHOVEL"]
    return f"{int(x)},{int(y)}"

def part2(data):
    ats, froms, betweens = parse(data)
    vars = set()
    for X, _, _ in ats:
        vars.add(X)
    for X, Y, _, _ in froms:
        vars.add(X)
        vars.add(Y)
    for X, Y, Z in betweens:
        vars.add(X)
        vars.add(Y)
        vars.add(Z)
    vars_index = {v: i for i, v in enumerate(vars)}
    
    height = (len(ats) + len(froms) + len(betweens))
    width = len(vars)
    A = np.zeros((height, width), dtype=int)
    B = np.zeros((height, 2), dtype=int)
    rule = 0
    for X, x, y in ats:
        A[rule, vars_index[X]] = 1
        B[rule,:] = (x,y)
        rule += 1
    for X, Y, x, y in froms:
        A[rule, vars_index[X]] = 1
        A[rule, vars_index[Y]] = -1
        B[rule, :] = x, y
        rule += 1
    for X, Y, Z in betweens:
        A[rule, vars_index[X]] = -2
        A[rule, vars_index[Y]] = 1
        A[rule, vars_index[Z]] = 1
        rule += 1
    
    x, _, _, _ = np.linalg.lstsq(A, B)
    xspot = vars_index["X"]
    x, y = x[xspot,:]
    return f"{round(x)},{round(y)}"

print(part1(test))
print(part1(data))

print(part2(data))