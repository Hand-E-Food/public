# https://adventofcode.com/2026/day/11
from collections.abc import Iterator


def solve_part_1(input_text: str) -> int:
    a = 2026
    for line in input_text.split('\n'):
        tokens = line.split(' ')
        assert tokens[0] == 'acc'
        assert tokens[1] == '='
        if len(tokens) > 5:
            assert tokens[5] == 'if'
            assert tokens[6] == 'acc'
            operator = tokens[7]
            threshold = int(tokens[8])
            if operator == '<':
                if a >= threshold:
                    continue
            elif operator == '>':
                if a <= threshold:
                    continue
            else:
                raise ValueError(f'Unknown operator "{operator}"')
        operator = tokens[3]
        if operator == '+':
            assert tokens[2] == 'acc'
            value = int(tokens[4])
            a = a + value
        elif operator == '-':
            assert tokens[4] == 'acc'
            value = int(tokens[2])
            a = value - a
        else:
            raise ValueError()
    return a

# https://adventofcode.com/2026/day/11#part2
def solve_part_2(input_text: str) -> int:
    lines = [line.split(' ') for line in reversed(input_text.split('\n'))]
    results = set(_reverse_solve(lines, 0, 2026))
    return len(results)

def _reverse_solve(lines: list[list[str]], index: int, prev_a: int) -> Iterator[int]:
    if index >= len(lines):
        yield prev_a
        return
    tokens = lines[index]
    index += 1
    # assert tokens[0] == 'acc'
    # assert tokens[1] == '='
    math_operator = tokens[3]
    if math_operator == '+':
        # assert tokens[2] == 'acc'
        value = int(tokens[4])
        next_a = prev_a - value
    elif math_operator == '-':
        value = int(tokens[2])
        # assert tokens[4] == 'acc'
        next_a = value - prev_a
    else:
        raise ValueError()
    if len(tokens) == 5:
        yield from _reverse_solve(lines, index, next_a)
    else:
        # assert tokens[5] == 'if'
        # assert tokens[6] == 'acc'
        comparison_operator = tokens[7]
        threshold = int(tokens[8])
        if comparison_operator == '<':
            if next_a < threshold:
                yield from _reverse_solve(lines, index, next_a)
            if prev_a >= threshold:
                yield from _reverse_solve(lines, index, prev_a)
        elif comparison_operator == '>':
            if next_a > threshold:
                yield from _reverse_solve(lines, index, next_a)
            if prev_a <= threshold:
                yield from _reverse_solve(lines, index, prev_a)
        else:
            raise ValueError(f'Unknown operator "{comparison_operator}"')
