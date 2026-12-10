from .model import Line, Mainboard, Point, Region


class Part2Solver:
    def __init__(self, mainboard: Mainboard) -> None:
        self.mainboard = mainboard
        self.points = {point for row in mainboard for point in row}
        self.lines = {line for point in self.points for line in point.lines.values()}
        self.regions = {region for line in self.lines for region in line.regions}

    def solve(self) -> None:
        has_changed = True
        while has_changed:
            has_changed = False
            for point in self.points:
                if self._resolve_point(point):
                    has_changed = True
            for line in self.lines:
                if self._resolve_line(line):
                    has_changed = True
            for region in self.regions:
                if self._resolve_region(region):
                    has_changed = True

        # if not (
        #     all(p.is_resolved for p in self.points) and
        #     all(l.is_resolved for l in self.lines) and
        #     all(r.is_resolved for r in self.regions)
        # ):
        self._print_mainboard()

    def _resolve_line(self, line: Line) -> bool:
        if line.is_resolved:
            return False
        if line.points[0].chain == line.points[1].chain:
            line.state = False
            return True
        if line.regions[0].state is not None and line.regions[1].state is not None:
            line.state = line.regions[0].state ^ line.regions[1].state
            return True
        return False

    def _resolve_point(self, point: Point) -> bool:
        if point.is_resolved:
            return False
        lines = point.lines.values()
        unresolved_lines = [line for line in lines if not line.is_resolved]
        if len(unresolved_lines) == 0:
            point.is_resolved = True
        elif sum(line.state is not False for line in lines) == 2:
            point.is_resolved = True
            for line in unresolved_lines:
                line.state = True
            return True
        elif sum(edge.state is True for edge in lines) == 2:
            point.is_resolved = True
            for line in unresolved_lines:
                line.state = False
            return True
        return False

    def _resolve_region(self, region: Region) -> bool:
        if region.is_resolved:
            return False
        for line in region.lines:
            if line.state is not None:
                neighbour = line.get_opposite_region(region)
                if neighbour.state is not None:
                    region.state = line.state ^ neighbour.state
                    return True
        return False

    def _print_mainboard(self) -> None:
        for row in self.mainboard:
            print(''.join(point.trace.char for point in row))

    def _set_line_state(self, line: Line, state: bool) -> None:
        if line.state == (not state):
            raise ValueError('Cannot set a line to opposing states.')
        if line.state is not None:
            return
        line.state = state
        if state is False:
            return
