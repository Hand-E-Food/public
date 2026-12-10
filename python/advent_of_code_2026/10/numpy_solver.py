from bisect import insort

import numpy as np

from .common import create_step_map, find_in_section
from .model import DIRECTIONS, Direction, Point, Points, Section

type Rectangle = tuple[int, int, int, int]

class NumpySolver:
    def __init__(self, section: Section) -> None:
        self.section = section
        self.step_map = create_step_map(section)
        self.robots = find_in_section(section, '@')
        self.shelters = find_in_section(section, 'S')
        self.areas = self._calculate_areas()

    def _calculate_areas(self) -> tuple[Rectangle, ...]:
        areas: list[Rectangle] = []
        for i, tl in enumerate(self.robots):
            br = self.shelters[i]
            areas.append((tl[0] - 1, tl[1] - 1, br[0] - tl[0] + 2, br[1] - tl[1] + 2))
        return tuple(areas)

    def solve(self) -> int:
        shelters = self.shelters
        best_steps, min_steps = self._create_min_steps()
        steps = 0
        encoded_robots = self._encode(self.robots)
        queued_states: list[tuple[int, int, int]] = [(
            self._calculate_score(steps, self.robots),
            steps,
            encoded_robots,
        )]
        min_steps[encoded_robots] = steps
        while len(queued_states) > 0:
            score, steps, encoded_robots = queued_states.pop()
            if score >= best_steps:
                break
            if steps > min_steps[encoded_robots]:
                continue
            steps += 1
            robots = self._decode(encoded_robots)
            for direction in DIRECTIONS:
                moved_robots = self._move(robots, direction)
                encoded_robots = self._encode(moved_robots)
                if min_steps[encoded_robots] > steps:
                    min_steps[encoded_robots] = steps
                    if moved_robots == shelters:
                        best_steps = steps
                    else:
                        score = self._calculate_score(steps, moved_robots)
                        if score < best_steps:
                            insort(
                                queued_states,
                                (score, steps, encoded_robots),
                                key=lambda a: -a[0],
                            )
        return int(best_steps)

    def _create_min_steps(self) -> tuple[int, np.ndarray]:
        _l, _t, w, h = self.areas[0]
        shape = self._encode(self.shelters) + 1
        dtype = np.uint8 if w * h < 16 * 16 else np.uint16
        best_score = int(np.iinfo(dtype).max)
        min_steps = np.full(shape, best_score, dtype=dtype)
        return best_score, min_steps

    def _calculate_score(self, steps: int, points: Points) -> int:
        return steps + max(self.step_map[y][x] for x, y in points)

    def _decode(self, value: int) -> Points:
        results: list[Point] = []
        for l, t, w, h in reversed(self.areas):
            value, y = divmod(value, h)
            value, x = divmod(value, w)
            results.append((x + l, y + t))
        return tuple(reversed(results))

    def _encode(self, points: Points) -> int:
        result = 0
        for i, (l, t, w, h) in enumerate(self.areas):
            x, y = points[i]
            result = (result * w + (x - l)) * h + (y - t)
        return result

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
