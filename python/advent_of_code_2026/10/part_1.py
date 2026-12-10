# https://adventofcode.com/2026/day/10

import math

from .common import create_step_map, find_in_section
from .model import Section, Sections


def solve(sections: Sections) -> int:
    return math.prod(_count_steps_to_shelters(section) for section in sections)

def _count_steps_to_shelters(section: Section) -> int:
    step_map = create_step_map(section)
    return sum(step_map[y][x] for x, y in find_in_section(section, '@'))
