from typing import Literal

type Grid = list[str]
type Side = Literal['n', 'e', 's', 'w']
type MundanePaths = dict[Side, dict[Side, int]]
type RecursivePaths = dict[Side, dict[Side, str]]
type Rooms = tuple[Room, ...]

OPPOSITE_SIDE: dict[Side, Side] = {'n': 's', 'e': 'w', 's': 'n', 'w': 'e'}
SIDES: list[Side] = ['n', 'e', 's', 'w']

class Room:
    def __init__(self, input_text: str) -> None:
        blocks = input_text.split('\n\n')
        self.name = blocks[0][6]
        self.recursive_grid = blocks[1].split('\n')
        self.mundane_grid = blocks[2].split('\n')
        self.mundane_paths: MundanePaths
        self.recursive_paths: RecursivePaths
