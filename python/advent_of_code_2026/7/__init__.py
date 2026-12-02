type Point = tuple[int, int]
type Landmark = tuple[str, Point]
type Group = dict[str, Point]
type Trio = tuple[str, str, str]
type Definitions = tuple[list[Group], list[Trio]]

ORIGIN = (0, 0)

def solve_part_1(input_text: str) -> str:
    return _solve(input_text, 'SHOVEL')

def solve_part_2(input_text: str) -> str:
    return _solve(input_text, 'X')

def _solve(input_text: str, target_name: str) -> str:
    groups, trios = _parse_input(input_text)
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(groups) - 1:
            parent = groups[i]
            for child in groups[i + 1:]:
                try:
                    landmark = next(l for l in parent if l in child)
                    _absorb_group(parent, child, landmark)
                    groups.remove(child)
                    changed = True
                except StopIteration:
                    pass
            i += 1
        for trio in trios[:]:
            for group in groups:
                matches = sum(name in group for name in trio)
                if matches >= 2:
                    if matches == 2:
                        _extrapolate_trio(trio, group)
                        changed = True
                    trios.remove(trio)
    x, y = groups[0][target_name]
    return f'{x},{y}'

def _parse_input(input_text: str) -> Definitions:
    master_group: Group = {}
    groups = [master_group]
    trios: list[Trio] = []
    lines = input_text.split('\n')
    for line in lines:
        tokens = line.split(' ')
        if tokens[2] == 'at':
            name, point = _parse_at(tokens)
            master_group[name] = point
        elif tokens[2] == 'between':
            trios.append(_parse_between(tokens))
        else:
            groups.append(_parse_offset(tokens))
    return groups, trios

def _parse_at(tokens: list[str]) -> Landmark:
    name = tokens[0]
    x, y = map(int, tokens[3].split(','))
    return name, (x, y)

def _parse_between(tokens: list[str]) -> Trio:
    a = tokens[3]
    b = tokens[0]
    c = tokens[5]
    return a, b, c

def _parse_offset(tokens: list[str]) -> Group:
    target = tokens[0]
    origin = tokens[4]
    dx, dy = map(int, tokens[2].split(','))
    return {origin: ORIGIN, target: (dx, dy)}

def _absorb_group(parent: Group, child: Group, landmark: str) -> None:
    x1, y1 = parent[landmark]
    x2, y2 = child[landmark]
    dx = x1 - x2
    dy = y1 - y2
    for name, (x, y) in child.items():
        parent[name] = x + dx, y + dy

def _extrapolate_trio(trio: Trio, group: Group) -> None:
    if trio[0] not in group:
        b = group[trio[1]]
        c = group[trio[2]]
        group[trio[0]] = 2 * b[0] - c[0], 2 * b[1] - c[1]
    elif trio[1] not in group:
        a = group[trio[0]]
        c = group[trio[2]]
        group[trio[1]] = (a[0] + c[0]) // 2, (a[1] + c[1]) // 2
    elif trio[2] not in group:
        a = group[trio[0]]
        b = group[trio[1]]
        group[trio[2]] = 2 * b[0] - a[0], 2 * b[1] - a[1]
