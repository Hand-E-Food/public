from collections.abc import Callable

from .definition import At, Between, Extrapolate, Offset
from .landmark import Landmark


def solve_part_1(input_text: str) -> str:
    landmarks = parse_input(input_text)
    location = landmarks['SHOVEL'].location
    return ','.join(map(str, location))

def solve_part_2(input_text: str) -> str:
    landmarks = parse_input(input_text)
    location = landmarks['X'].location
    return ','.join(map(str, location))

def parse_input(input_text: str) -> dict[str, Landmark]:
    landmarks: dict[str, Landmark] = {}
    def get_landmark(name: str):
        return landmarks.setdefault(name, Landmark(name))
    lines = input_text.split('\n')
    for line in lines:
        tokens = line.split(' ')
        if tokens[2] == 'at':
            parse_at(tokens, get_landmark)
        elif tokens[2] == 'between':
            parse_between(tokens, get_landmark)
        else:
            parse_offset(tokens, get_landmark)
    return landmarks

def parse_at(tokens: list[str], get_landmark: Callable[[str], Landmark]) -> None:
    name = tokens[0]
    x, y = map(int, tokens[3].split(','))
    get_landmark(name).define(At(x, y))

def parse_between(tokens: list[str], get_landmark: Callable[[str], Landmark]) -> None:
    name = tokens[0]
    a = get_landmark(tokens[3])
    b = get_landmark(name)
    c = get_landmark(tokens[5])
    b.define(Between(a, c))
    a.define(Extrapolate(c, b))
    c.define(Extrapolate(a, b))

def parse_offset(tokens: list[str], get_landmark: Callable[[str], Landmark]) -> None:
    name = tokens[0]
    target = get_landmark(name)
    origin = get_landmark(tokens[4])
    dx, dy = map(int, tokens[2].split(','))
    target.define(Offset(origin,  dx,  dy))
    origin.define(Offset(target, -dx, -dy))
