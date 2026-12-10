from .model import OPPOSITE_SIDE, SIDES, Room, Side

type RecursiveSteps = dict[str, dict[Side, dict[Side, int]]]

class RecursiveDeploymentCalculator:
    def __init__(self, rooms: dict[str, Room]) -> None:
        self.rooms = rooms

    def calculate_shortest_path(self, name: str, recursion: int) -> int:
        # name / entry_side / exit_side / steps
        steps = self._initialise_steps()
        for _ in range(-1, recursion):
            steps = self._calculate_recursion(steps)
        return steps[name]['w']['e'] - 1

    def _initialise_steps(self) -> RecursiveSteps:
        path_steps: RecursiveSteps = {}
        for room in self.rooms.values():
            room_steps = {}
            path_steps[room.name] = room_steps
            for entry_side, exits in room.mundane_paths.items():
                entry_steps = {}
                room_steps[entry_side] = entry_steps
                for exit_side, mundane_steps in exits.items():
                    entry_steps[exit_side] = mundane_steps
        return path_steps

    def _calculate_recursion(self, prev_steps: RecursiveSteps) -> RecursiveSteps:
        next_steps: RecursiveSteps = {}
        for room in self.rooms.values():
            room_steps = {}
            next_steps[room.name] = room_steps
            for entry_side, exits in room.recursive_paths.items():
                entry_steps = {}
                room_steps[entry_side] = entry_steps
                for exit_side, path in exits.items():
                    steps = self._calculate_steps(prev_steps, entry_side, path)
                    next_steps[room.name][entry_side][exit_side] = steps
        return next_steps

    def _calculate_steps(self, path_steps: RecursiveSteps, entry_side: Side, path: str) -> int:
        steps = 0
        for token in path.split(','):
            name, exit_side = token
            assert exit_side in SIDES
            steps += path_steps[name][entry_side][exit_side]
            entry_side = OPPOSITE_SIDE[exit_side]
        return steps
