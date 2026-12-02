import math


def solve_part_1(input_text: str) -> str:
    seed, start, length = _parse_input(input_text)
    return _solve(seed, start, length)

def solve_part_2(input_text: str) -> str:
    seed, start, length = _parse_input(input_text)
    start += 100_000_000_000_000
    return _solve(seed, start, length)

def _parse_input(input_text: str) -> tuple[str, int, int]:
    values = [line.split(': ', 1)[1] for line in input_text.split('\n')]
    return values[0], int(values[1]), int(values[2])

def _solve(seed: str, password_start: int, password_length: int) -> str:
    password_end = password_start + password_length
    password = ''.join(_get_character(seed, i) for i in range(password_start, password_end))
    return password

def _get_character(seed: str, character_index: int) -> str:
    '''Extrapolates the seed to get the character at the specified index.

    Args:
        seed: Password seed.
        character_index: 1-based absolute index of the character to get.
    
    Returns:
        Character at specified index after extrapolating the seed.
    '''
    while character_index > len(seed):
        # Length of the block copied to get this character.
        copy_length = math.ceil((math.sqrt(1 + 8 * (character_index - len(seed))) - 1) / 2)
        # 1-based absolute index of where the copy started.
        source_start = copy_length
        # 1-based absolute index of where the copy was placed.
        target_start = len(seed) + source_start * (source_start - 1) // 2 + 1
        # 0-based index relative to target_start of which character we're retrieving.
        target_index = character_index - target_start
        # 0-based index relative to source_start where this character was copied from.
        source_index = copy_length - target_index - 1
        # 1-based absolute index of character that was copied.
        character_index = source_start + source_index
    # Return the character at the 1-based absolute index in the seed.
    return seed[character_index - 1]

#          111111111
# 123456789012345678 - 1-based index
# ------------------
# seed12233344455555 - Theoretical extrapolated seed, numbers representing copied chunks.
#                 |  - I want this character
#              abcde - which is in a chunk
#     edcba          - that was copied from here
#      |             - so I want this character
#      ab            - which is in a chunk
#  ba                - that was copied from here
#   |                - so I want this character
#   e                - found in the seed.
