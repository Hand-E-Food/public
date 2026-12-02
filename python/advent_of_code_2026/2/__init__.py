WAYPOINTS = 'roygbv'

def solve_part_1(input_text: str) -> int:
    waypoints = WAYPOINTS * 2
    total = 0
    i = 0
    for instruction in input_text:
        distance = waypoints.index(instruction, i + 1) - i
        total += distance
        i = (i + distance) % 6
    return total

def solve_part_2(input_text: str) -> int:
    new_input = ''
    for waypoint in WAYPOINTS[0] + ''.join(reversed(WAYPOINTS[1:])):
        for instruction in input_text:
            if waypoint == instruction:
                new_input += instruction
    return solve_part_1(new_input)
