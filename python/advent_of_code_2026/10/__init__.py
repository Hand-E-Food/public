from . import part_1, part_2
from .model import Cell, Section, Sections


def solve_part_1(input_text: str) -> int:
    return part_1.solve(_parse_input(input_text))

def solve_part_2(input_text: str) -> int:
    return part_2.solve(_parse_input(input_text))

def _parse_input(input_text: str) -> Sections:
    return [_parse_section(section) for section in input_text.split('\n\n')]

def _parse_section(input_text: str) -> Section:
    return [_parse_line(line) for line in input_text.split('\n')]

def _parse_line(input_text: str) -> list[Cell]:
    return [_parse_cell(cell) for cell in input_text]

def _parse_cell(input_text: str) -> Cell:
    if input_text == '.' or input_text == '#' or input_text == '@' or input_text == 'S':
        return input_text
    raise ValueError()
