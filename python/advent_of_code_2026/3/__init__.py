from collections.abc import Iterator

type Coord = tuple[int, int]
type Trio = tuple[Coord, Coord, Coord]

class SquareFinder:
    def __init__(self, input_text: str) -> None:
        self.grid = input_text.split('\n')
        self.max_h = len(self.grid)
        self.max_w = len(self.grid[0])

    def solve(self) -> int:
        count = 0
        for x in range(self.max_w - 1):
            for y in range(self.max_h - 1):
                if self._is_tree(x, y):
                    count += sum(
                        all(self._is_tree(*coords) for coords in trio)
                        for trio in self._get_squares_coords(x, y)
                    )
        return count

    def _is_tree(self, x: int, y: int) -> bool:
        return 0 <= y < self.max_h and 0 <= x < self.max_w and self.grid[y][x] == '#'

    def _get_squares_coords(self, x: int, y: int) -> Iterator[Trio]:
        raise NotImplementedError()

def solve_part_1(input_text: str) -> int:
    class SquareFinder1(SquareFinder):
        def _get_squares_coords(self, x: int, y: int) -> Iterator[Trio]:
            for s in range(1, min(self.max_w - x, self.max_h - y)):
                yield (
                    (x+s, y  ),
                    (x+s, y+s),
                    (x  , y+s),
                )
    return SquareFinder1(input_text).solve()

def solve_part_2(input_text: str) -> int:
    class SquareFinder2(SquareFinder):
        def _get_squares_coords(self, x: int, y: int) -> Iterator[Trio]:
            for i in range(1, min(self.max_w - x, self.max_h - y)):
                for j in range(max(x, self.max_h - y - i)):
                    yield (
                        (x+i  , y+j  ),
                        (x+i-j, y+j+i),
                        (x-j  , y+i  ),
                    )
    return SquareFinder2(input_text).solve()
