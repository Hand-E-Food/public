from .landmark import Landmark
from .point import Point


class Definition:
    def __init__(self, priority: int) -> None:
        self.priority = priority
        self.references: set[Landmark] = set()

    def calculate(self) -> Point:
        raise NotImplementedError()

class At(Definition):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(1)
        self.location = x, y

    def __repr__(self) -> str:
        return f'is at {self.location[0]},{self.location[1]}'

    def calculate(self) -> Point:
        return self.location

class Offset(Definition):
    def __init__(self, origin: Landmark, dx: int, dy: int) -> None:
        super().__init__(2)
        self.origin = origin
        self.dx = dx
        self.dy = dy
        self.references.add(origin)

    def __repr__(self) -> str:
        return f'is {self.dx:+},{self.dy:+} from {self.origin.name}'

    def calculate(self) -> Point:
        x, y = self.origin.location
        return x + self.dx, y + self.dy

class Between(Definition):
    def __init__(self, a: Landmark, b: Landmark) -> None:
        super().__init__(3)
        self.a = a
        self.b = b
        self.references.add(a)
        self.references.add(b)

    def __repr__(self) -> str:
        return f'is between {self.a.name} and {self.b.name}'

    def calculate(self) -> Point:
        a = self.a.location
        b = self.b.location
        return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2

class Extrapolate(Definition):
    def __init__(self, end: Landmark, mid: Landmark) -> None:
        super().__init__(4)
        self.end = end
        self.mid = mid
        self.references.add(end)
        self.references.add(mid)

    def __repr__(self) -> str:
        return f'is twice as far as {self.mid.name} is from {self.end.name}'

    def calculate(self) -> Point:
        end = self.end.location
        mid = self.mid.location
        return 2 * mid[0] - end[0], 2 * mid[1] - end[1]
