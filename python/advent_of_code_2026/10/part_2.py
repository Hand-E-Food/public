# https://adventofcode.com/2026/day/10#part2

import math

from .common import find_in_section
from .list_solver import ListSolver
from .model import Section, Sections
from .numpy_solver import NumpySolver

type Rectangle = tuple[int, int, int, int]

def solve(sections: Sections) -> int:
    return math.prod(map(_solve_section, sections))

def _solve_section(section: Section) -> int:
    if len(find_in_section(section, '@')) < 4:
        try:
            return NumpySolver(section).solve()
        except MemoryError:
            pass
    return ListSolver(section).solve()
