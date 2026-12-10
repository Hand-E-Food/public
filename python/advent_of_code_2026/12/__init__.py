from .model import Room, Rooms
from .mundane_grid_calculator import MundaneGridCalculator
from .recursive_deployment_calculator import RecursiveDeploymentCalculator
from .recursive_grid_calculator import RecursiveGridCalculator


def solve_part_1(input_text: str) -> int:
    rooms = {room.name: room for room in _parse_input(input_text)}
    return RecursiveDeploymentCalculator(rooms).calculate_shortest_path('T', 8)

def solve_part_2(input_text: str) -> int:
    return 0

def _parse_input(input_text: str) -> Rooms:
    rooms = tuple(Room(block) for block in input_text.split('\n\n\n'))
    indexed_rooms = {room.name: room for room in rooms}
    for room in rooms:
        room.mundane_paths = MundaneGridCalculator(room).calculate_paths()
    for room in rooms:
        room.recursive_paths = RecursiveGridCalculator(room, indexed_rooms).calculate_paths()
    return rooms
