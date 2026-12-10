from .model import Mainboard, Point


class Part1Solver:
    def __init__(self, mainboard: Mainboard) -> None:
        self.mainboard = mainboard

    def solve(self) -> None:
        for row in self.mainboard:
            for point in row:
                self._resolve_point(point)

    def _resolve_point(self, point: Point) -> None:
        if point.is_resolved:
            return
        lines = point.lines.values()
        unresolved_lines = [line for line in lines if not line.is_resolved]
        if len(unresolved_lines) == 0:
            point.is_resolved = True
        elif sum(line.state is not False for line in lines) == 2:
            point.is_resolved = True
            for line in unresolved_lines:
                line.state = True
            for line in unresolved_lines:
                self._resolve_point(line.get_opposite_point(point))
        elif sum(edge.state is True for edge in lines) == 2:
            point.is_resolved = True
            for line in unresolved_lines:
                line.state = False
            for line in unresolved_lines:
                self._resolve_point(line.get_opposite_point(point))
