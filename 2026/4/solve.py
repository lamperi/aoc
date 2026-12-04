from pathlib import Path
from collections import deque

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

def parse(data):
    return data.splitlines()

    
def is_valid(sequence, barcode):
    l = len(sequence)
    return all(
        sequence[index % l] == color
        for index, color in enumerate(barcode)
        if color != "?")

def compute_instructions_dfs(barcode):
    
    candidates = set(c for c in barcode if c != "?")
    if not candidates:
        return 1

    def recurse(current, i):
        if current and is_valid(current, barcode):
            return i

        c = barcode[i]
        if c != "?":
            return recurse(current + c, i+1)

        return min(
            recurse(current + cand, i+1)
            for cand in candidates
        )

    current = ""
    return recurse(current, 0)
        
def compute_instructions_bfs(barcode):
    
    candidates = set(c for c in barcode if c != "?")
    if not candidates:
        return 1
    
    candidate_instructions = deque([""])
    while True:
        inst = candidate_instructions.popleft()
        if inst and is_valid(inst, barcode):
            return len(inst)

        next_color = barcode[len(inst)]
        if next_color == "?":
            for cand in candidates:
                next_inst = inst + cand
                candidate_instructions.append(next_inst)
        else:
            next_inst = inst + next_color
            candidate_instructions.append(next_inst)

def compute_min_instructions(barcode):
    joker = frozenset("?")
    for length in range(1, len(barcode)+1):
        if all(
            len(set(barcode[index::length]) - joker) <= 1
            for index in range(0, length)
        ):
            return length

import random

def part1(data):
    barcodes = parse(data)
    total = 0
    for barcode in barcodes:
        solver = random.choice([compute_instructions_bfs, compute_instructions_dfs, compute_min_instructions])
        v = solver(barcode)
        total += v
    return total

def part2(data):
    parsed = parse(data)
    barcode = "".join(parsed)
    return compute_min_instructions(barcode)

print(part1(test))
print(part1(data))

print(part2(test2))
print(part2(data))