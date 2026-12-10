from bisect import insort

from .common import create_step_map, find_in_section
from .model import DIRECTIONS, Direction, Point, Points, Section

type Rectangle = tuple[int, int, int, int]

class ListSolver:
    def __init__(self, section: Section) -> None:
        self.section = section
        self.step_map = create_step_map(section)
        self.robots = find_in_section(section, '@')
        self.shelters = find_in_section(section, 'S')

    def solve(self) -> int:
        shelters = self.shelters
        best_steps, min_steps = self._create_min_steps()
        steps = 0
        robots = self.robots
        queued_states: list[tuple[int, int, Points]] = [(
            self._calculate_score(steps, robots),
            steps,
            robots,
        )]
        min_steps[robots] = steps
        while len(queued_states) > 0:
            score, steps, robots = queued_states.pop()
            if score >= best_steps:
                break
            if steps > min_steps[robots]:
                continue
            steps += 1
            for direction in DIRECTIONS:
                moved_robots = self._move(robots, direction)
                if min_steps.get(moved_robots, steps + 1) > steps:
                    min_steps[moved_robots] = steps
                    if moved_robots == shelters:
                        best_steps = steps
                    else:
                        score = self._calculate_score(steps, moved_robots)
                        if score < best_steps:
                            insort(
                                queued_states,
                                (score, steps, moved_robots),
                                key=lambda a: -a[0],
                            )
        return int(best_steps)

    def _create_min_steps(self) -> tuple[int, dict[Points, int]]:
        best_score = len(self.section) * len(self.section[0])
        min_steps: dict[Points, int] = {}
        return best_score, min_steps

    def _calculate_score(self, steps: int, points: Points) -> int:
        return steps + max(self.step_map[y][x] for x, y in points)

    def _move(self, points: Points, direction: Direction) -> Points:
        dx, dy = direction
        moved_points: list[Point] = []
        for point in points:
            x, y = point
            x += dx
            y += dy
            if self.section[y][x] == '#':
                moved_points.append(point)
            else:
                moved_points.append((x, y))
        return tuple(moved_points)
