from typing import Literal

type Direction = Literal['N', 'E', 'S', 'W']
type Mainboard = list[list[Point]]
type State = bool | None

class Trace:
    def __init__(self, char: str, score: int, lines: dict[Direction, bool]) -> None:
        self.char = char
        self.score = score
        self.lines = lines

_TRACES = (
    Trace('#',  0, {'N': False, 'E': False, 'S': False, 'W': False}),
    Trace('|',  2, {'N':  True, 'E': False, 'S':  True, 'W': False}),
    Trace('-',  3, {'N': False, 'E':  True, 'S': False, 'W':  True}),
    Trace('F',  5, {'N': False, 'E':  True, 'S':  True, 'W': False}),
    Trace('7',  7, {'N': False, 'E': False, 'S':  True, 'W':  True}),
    Trace('L', 11, {'N':  True, 'E':  True, 'S': False, 'W': False}),
    Trace('J', 13, {'N':  True, 'E': False, 'S': False, 'W':  True}),
    Trace('.',  0, {}),
)

class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.lines: dict[Direction, Line] = {}
        self.chain: int = x * 1000 + y
        self.is_resolved: bool = False

    def __str__(self) -> str:
        return self.trace.char

    def parse(self, char: str) -> None:
        states = next(trace for trace in _TRACES if trace.char == char).lines
        for direction in states:
            if direction in self.lines:
                self.lines[direction].state = states[direction]
            elif states[direction]:
                raise ValueError(f'Cannot apply "{char}" at {self.x},{self.y}.')
        self.is_resolved = all(line.state is not None for line in self.lines.values())

    @property
    def total_score(self) -> int:
        return self.trace.score * (1 + self.y + self.x * 1000)

    @property
    def trace(self) -> Trace:
        for trace in _TRACES:
            if all(trace.lines[d] is self._get_line_state(d) for d in trace.lines):
                return trace
        return next(trace for trace in _TRACES if len(trace.lines) == 0)

    def _get_line_state(self, direction: Direction) -> State:
        return self.lines[direction].state if direction in self.lines else False

class Region:
    def __init__(self):
        self.state: State = None
        self.lines: list[Line] = []

    @property
    def is_resolved(self) -> bool:
        return self.state is not None

class Line:
    def __init__(self):
        self.state: State = None
        self.points: list[Point] = []
        self.regions: list[Region] = []

    def get_opposite_point(self, point: Point) -> Point:
        return next(p for p in self.points if p is not point)

    def get_opposite_region(self, region: Region) -> Region:
        return next(r for r in self.regions if r is not region)

    @property
    def is_resolved(self) -> bool:
        return self.state is not None
