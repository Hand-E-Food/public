from .model import OPPOSITE_SIDE, RecursivePaths, Room, Side

DIRECTIONS = {'n': (0, -1), 'e': (1, 0), 's': (0, 1), 'w': (-1, 0)}

class NoPathError(RuntimeError): ...

class RecursiveGridCalculator:
    def __init__(self, room: Room, rooms: dict[str, Room]) -> None:
        self.grid = room.recursive_grid
        self.rooms = rooms
        self.h = len(self.grid)
        self.w = len(self.grid[0])
        self.exits: dict[Side, tuple[int, int]] = {
            'n': (self.w // 2, 0          ),
            'e': (self.w - 1 , self.h // 2),
            's': (self.w // 2, self.h - 1 ),
            'w': (0          , self.h // 2),
        }

    def calculate_paths(self) -> RecursivePaths:
        paths: RecursivePaths = {}
        for entry_side, entry_point in self.exits.items():
            entry_paths: dict[Side, str] = {}
            paths[entry_side] = entry_paths
            for exit_side, exit_point in self.exits.items():
                if entry_side != exit_side:
                    try:
                        entry_paths[exit_side] = self._find_path(
                            entry_side, *entry_point,
                            exit_side, *exit_point)
                    except NoPathError:
                        pass
        return paths

    def _find_path(self, d1: Side, x1: int, y1: int, d2: Side, x2: int, y2: int) -> str:
        if 0 <= x1 < self.w and 0 <= y1 < self.h:
            room = self.rooms[self.grid[y1][x1]]
            for exit_side in room.mundane_paths[d1]:
                if x1 == x2 and y1 == y2 and exit_side == d2:
                    return room.name + exit_side
                try:
                    dx, dy = DIRECTIONS[exit_side]
                    return room.name + exit_side + ',' + self._find_path(
                        OPPOSITE_SIDE[exit_side], x1 + dx, y1 + dy,
                        d2, x2, y2)
                except NoPathError:
                    pass
        raise NoPathError()
