import math


def solve_part_1(input_text: str) -> int:
    return solve(input_text, True)

def solve_part_2(input_text) -> int:
    return solve(input_text, False)

def solve(input_text: str, most: bool) -> int:
    ids = [int(i) for i in input_text.split('\n') if i != '']
    counts = {}
    for id in ids:
        counts[id] = counts.get(id, 0) + 1
    counts = sorted(counts.items(), key=lambda c: c[1], reverse=most)
    return math.prod(x[0] for x in counts[:3])
