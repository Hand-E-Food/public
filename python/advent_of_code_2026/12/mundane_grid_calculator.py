from .model import MundanePaths, Room, Side

type StepsGrid = list[list[int | None]]

class MundaneGridCalculator:
    def __init__(self, room: Room) -> None:
        self.grid = room.mundane_grid
        self.h = len(self.grid)
        self.w = len(self.grid[0])
        self.exits: dict[Side, tuple[int, int]] = {
            'n': (self.w // 2, 0          ),
            'e': (self.w - 1 , self.h // 2),
            's': (self.w // 2, self.h - 1 ),
            'w': (0          , self.h // 2),
        }

    def calculate_paths(self) -> MundanePaths:
        paths: MundanePaths = {}
        steps_grid: StepsGrid = []
        for y in range(self.h):
            steps_grid.append([None] * self.w)
        for entry_side, entry in self.exits.items():
            for y in range(self.h):
                row = steps_grid[y]
                for x in range(self.w):
                    row[x] = None
            self._walk_distance(steps_grid, *entry, 1)
            entry_paths: dict[Side, int] = {}
            paths[entry_side] = entry_paths
            for exit_side, (x, y) in self.exits.items():
                if exit_side == entry_side:
                    continue
                value = steps_grid[y][x]
                if value is None:
                    continue
                entry_paths[exit_side] = value
        return paths

    def _walk_distance(self, steps_grid: StepsGrid, x: int, y: int, steps: int) -> None:
        if (
            0 <= x < self.w and
            0 <= y < self.h and
            self.grid[y][x] == '.' and
            steps_grid[y][x] is None
        ):
            steps_grid[y][x] = steps
            steps += 1
            for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
                self._walk_distance(steps_grid, x + dx, y + dy, steps)
