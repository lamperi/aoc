from pathlib import Path
from collections import deque

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""
test2 = (HERE / "test_input2.txt").read_text() if (HERE / "test_input2.txt").exists() else test

def parse(data) -> list[str]:
    buttons = []
    for token in data.split():
        inst = token[1:-1]
        if inst in "0123456789":
            buttons.append(("num", inst))
        elif inst[0] in "*/":
            buttons.append((inst[0], int(inst[1:])))
        elif "->" in inst:
            a, b = inst.split("->")
            buttons.append(("->", a, b))
        elif inst == "oct" or inst == "bksp":
            buttons.append((inst,))
    return buttons

def play_with_microwave(buttons, *, part1_stop_check = None, part2_stop_check = None):
    seen = set()
    q = deque([(0, "0")])
    while q:
        presses, value = q.popleft()
        for button in buttons:
            match button:
                case ("num", num):
                    new_value = value + num if value != "0" else num
                case ("*", num):
                    new_value = str(int(value) * int(num))
                case ("/", num):
                    new_value = str(int(value) // int(num))
                case ("->", a, b):
                    new_value = value.replace(a, b)
                case ("oct",):
                    new_value = oct(int(value))[2:]
                case ("bksp",):
                    new_value = value[:-1] if len(value) > 1 else "0"

            if part2_stop_check and part2_stop_check(new_value):
                continue

            if new_value not in seen:
                seen.add(new_value)
                
                if part1_stop_check and part1_stop_check(presses + 1):
                    continue
                
                q.append((presses + 1, new_value))
            
    return sum(int(s) for s in seen)

def part1(data):
    buttons = parse(data)
    return play_with_microwave(buttons, part1_stop_check = lambda presses: presses == 3)

def part2(data):
    buttons = parse(data)
    return play_with_microwave(buttons, part2_stop_check = lambda button: len(button) > 4)

print(part1(test))
print(part1(data))

print(part2(test2))
print(part2(data))