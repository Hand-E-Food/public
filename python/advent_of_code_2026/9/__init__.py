from .model import Line, Mainboard, Point, Region
from .part_1 import Part1Solver
from .part_2 import Part2Solver


# https://adventofcode.com/2026/day/9
def solve_part_1(input_text: str) -> int:
    mainboard = _get_mainboard(input_text)
    Part1Solver(mainboard).solve()
    return _total_score(mainboard)

# https://adventofcode.com/2026/day/9#part2
def solve_part_2(input_text: str) -> int:
    mainboard = _get_mainboard(input_text)
    Part2Solver(mainboard).solve()
    return _total_score(mainboard)

def _get_mainboard(input_text: str) -> Mainboard:
    input_lines = input_text.split('\n')
    mainboard = _create_mainboard(len(input_lines[0]), len(input_lines))
    for y, input_line in enumerate(input_lines):
        for x, char in enumerate(input_line):
            mainboard[y][x].parse(char)
    return mainboard

def _create_mainboard(width, height) -> Mainboard:
    mainboard: Mainboard = []
    exterior = Region()
    exterior.state = False
    for y in range(height):
        row = []
        mainboard.append(row)
        for x in range(width):
            point = Point(x, y)
            row.append(point)
            if y > 0:
                neighbour = mainboard[y-1][x]
                line = neighbour.lines['S'] = point.lines['N'] = Line()
                line.points.append(point)
                line.points.append(neighbour)
                if x == 0 or x == width - 1:
                    line.regions.append(exterior)
                    exterior.lines.append(line)
            if x > 0:
                neighbour = mainboard[y][x-1]
                line = neighbour.lines['E'] = point.lines['W'] = Line()
                line.points.append(point)
                line.points.append(neighbour)
                if y == 0 or y == height - 1:
                    line.regions.append(exterior)
                    exterior.lines.append(line)
    for y in range(1, height):
        for x in range(1, width):
            region = Region()
            nw_point = mainboard[y-1][x-1]
            se_point = mainboard[y][x]
            lines = (
                nw_point.lines['E'],
                se_point.lines['N'],
                se_point.lines['W'],
                nw_point.lines['S'],
            )
            for line in lines:
                region.lines.append(line)
                line.regions.append(region)
    return mainboard

def _total_score(mainboard: Mainboard) -> int:
    return sum(point.total_score for row in mainboard for point in row)
