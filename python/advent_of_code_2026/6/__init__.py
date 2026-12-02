class Light:
    def __init__(self, light_id: int) -> None:
        self.anchor: tuple[int, int] | None = None
        self.id = light_id
        self.links: set[Light] = set()
        self.location: tuple[int, int] | None = None
        self.is_answer: bool = False

    @property
    def is_corner(self) -> bool:
        return len(self.links) == 2

    @property
    def is_edge(self) -> bool:
        return len(self.links) == 3

    @property
    def is_interior(self) -> bool:
        return len(self.links) == 4

    @property
    def is_tangled(self) -> bool:
        return self.location is None

    def translate(self, dx: int, dy: int) -> None:
        if self.location is None:
            raise ValueError('Cannot translate tangled light.')
        x, y = self.location
        self.location = (x + dx, y + dy)

    def flip_over_x(self, x_axis: int):
        if self.location is None:
            raise ValueError('Cannot flip tangled light.')
        x, y = self.location
        dx = x - x_axis
        self.location = (x_axis - dx, y)

    def flip_over_y(self, y_axis: int):
        if self.location is None:
            raise ValueError('Cannot flip tangled light.')
        x, y = self.location
        dy = y - y_axis
        self.location = (x, y_axis - dy)

    def rotate_around(self, x_origin: int, y_origin: int):
        if self.location is None:
            raise ValueError('Cannot rotate tangled light.')
        x, y = self.location
        dx, dy = x - x_origin, y - y_origin
        self.location = (x_origin - dy, y_origin + dx)

def solve_part_1(input_text: str) -> int:
    lights = _read_lights(input_text)
    max_x, max_y = _untangle(lights)
    centre_location = (max_x / 2, max_y / 2)
    centre_light = next(light for light in lights if light.location == centre_location)
    return centre_light.id

def solve_part_2(input_text: str) -> str:
    lights = _read_lights(input_text)
    _untangle(lights)
    answer_light = next(light for light in lights if light.is_answer)
    # Translate for first anchor
    anchor_light_1 = next(light for light in lights if light.anchor is not None)
    assert anchor_light_1.anchor is not None and anchor_light_1.location is not None
    x1, y1 = anchor_light_1.anchor
    dx, dy = x1 - anchor_light_1.location[0], y1 - anchor_light_1.location[1]
    for light in lights:
        light.translate(dx, dy)
    # Try all 8 orientations to fit other anchors
    anchor_lights = {
        light for light in lights
        if light.anchor is not None
        and light != anchor_light_1
    }
    important_lights = {*anchor_lights, answer_light}
    for _flip in range(2):
        for _rotate in range(4):
            if all(light.location == light.anchor for light in anchor_lights):
                assert answer_light.location is not None
                return ','.join(map(str, answer_light.location))
            for light in important_lights:
                light.rotate_around(x1, y1)
        for light in important_lights:
            light.flip_over_x(x1)
    return 'No solution'

def _read_lights(input_text: str) -> list[Light]:
    lights: dict[int, Light] = {}
    for line in input_text.split('\n'):
        if '-' in line:
            source, targets = line.split('-', 1)
            source = int(source)
            targets = (int(light) for light in targets.split(','))
            for target in targets:
                source_light = lights.setdefault(source, Light(source))
                target_light = lights.setdefault(target, Light(target))
                source_light.links.add(target_light)
                target_light.links.add(source_light)
        else:
            source, anchor = line.split('(', 1)
            source = int(source)
            anchor = anchor[:-1]
            if anchor == '?':
                lights[source].is_answer = True
            else:
                anchor = tuple(int(n) for n in anchor.split(',', 1))
                assert len(anchor) == 2
                lights[source].anchor = anchor
    return list(lights.values())

def _untangle(lights: list[Light]) -> tuple[int, int]:
    x = y = 0
    row: list[Light] = []
    # Untangle the top edge
    light = next(light for light in lights if light.is_corner)
    while True:
        light.location = (x, y)
        row.append(light)
        if light.is_corner and x > 0:
            break
        x += 1
        light = next(
            linked_light for linked_light in light.links
            if linked_light.is_tangled
            and not linked_light.is_interior
        )
    # Walk the previous untangled row to untangle the next row.
    while y == 0 or row[0].is_edge:
        y += 1
        for x, light in enumerate(row):
            light = next(linked_light for linked_light in light.links if linked_light.is_tangled)
            light.location = (x, y)
            row[x] = light
    # Return highest x and y.
    return x, y
