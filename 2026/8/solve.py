from pathlib import Path

HERE = Path(__file__).parent
data = (HERE / "input.txt").read_text()
test = (HERE / "test_input.txt").read_text() if (HERE / "test_input.txt").exists() else ""

def parse(data):
    seed, start, length = data.splitlines()
    seed = seed.split()[1]
    start = int(start.split()[2])
    length = int(length.split()[2])
    return seed, start, length

def build_full_seed(seed, start, length):
    copy_step = 0
    while len(seed) < start + length:
        seed += seed[copy_step:copy_step+copy_step+1:][::-1]
        copy_step += 1
    return seed

def part1(data):
    seed, start, length = parse(data)
    seed = build_full_seed(seed, start, length)
    return seed[start-1:start+length-1]

def binsearch_demo(data):
    seed, start, length = parse(data)
    haystack = build_full_seed(seed, start, length)
    answer = []
    for needle in range(start-1, start+length-1):
        print("Search Index", needle)
        needle, trace = binsearch(needle, len(seed))
        for i, t in enumerate(trace, start=1):
            print(f"Step #{i}: {haystack[:t] + haystack[t].upper() + haystack[t+1:]}")
            print(f"         " + " "*t + "^")
        answer.append(needle)
    return "".join(seed[a] for a in answer)

def binsearch(needle, seed_len):
    supposed_len = lambda steps: (steps * (steps+1)) // 2 + seed_len
    trace = [needle]
    while needle >= seed_len:
        #print(haystack[:needle] + haystack[needle].upper() + haystack[needle+1:])
        lo = 0
        hi = needle
        while lo + 1 < hi:
            mid = (hi + lo) // 2
            l = supposed_len(mid)
            if l > needle:
                hi = mid
            else:
                lo = mid
        offset = needle - supposed_len(lo)
        needle = lo + lo - offset
        trace.append(needle)
    return needle, trace

def part2(data):
    seed, start, length = parse(data)
    start += 100000000000000
    answer = []
    for needle in range(start-1, start+length-1):
        needle, _ = binsearch(needle, len(seed))
        answer.append(seed[needle])
    return "".join(answer)

binsearch_demo(test)

assert part1(test) == "dceacbed"
print(part1(data))

assert part2(test) == "edebcaac"
print(part2(data))