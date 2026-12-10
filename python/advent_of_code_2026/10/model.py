from typing import Literal

type Cell = Literal['.', '#', '@', 'S']
type Direction = tuple[Literal[-1, 0, 1], Literal[-1, 0, 1]]
type Point = tuple[int, int]
type Points = tuple[Point, ...]
type Section = list[list[Cell]]
type Sections = list[Section]
type StepMap = list[list[int]]

DIRECTIONS: list[Direction] = [
    (+0, -1),
    (+1, +0),
    (+0, +1),
    (-1, +0),
]
