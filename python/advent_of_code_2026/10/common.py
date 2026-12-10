from .model import DIRECTIONS, Cell, Point, Points, Section, StepMap


def create_step_map(section):
    width = len(section[0])
    height = len(section)
    default_steps = width * height
    step_map: StepMap = []
    for y in range(height):
        step_map.append([default_steps] * width)
    for point in find_in_section(section, 'S'):
        x, y = point
        _map_steps(section, step_map, x, y, 0)
    return step_map

def find_in_section(section: Section, cell: Cell) -> Points:
    points: list[Point] = []
    width = len(section[0])
    height = len(section)
    for y in range(height):
        for x in range(width):
            if section[y][x] == cell:
                points.append((x, y))
    return tuple(points)

def _map_steps(section: Section, step_map: StepMap, x: int, y: int, step: int) -> None:
    if step_map[y][x] > step:
        step_map[y][x] = step
        for dx, dy in DIRECTIONS:
            if section[y+dy][x+dx] != '#':
                _map_steps(section, step_map, x+dx, y+dy, step+1)
