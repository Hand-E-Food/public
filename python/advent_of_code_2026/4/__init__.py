def solve_part_1(input_text: str) -> int:
    return sum(map(_solve_barcode, input_text.split('\n')))

def solve_part_2(input_text: str) -> int:
    return _solve_barcode(input_text.replace('\n', ''))

def _solve_barcode(barcode: str) -> int:
    for block_size in range(1, len(barcode)):
        if _is_valid_interval(barcode, block_size):
            return block_size
    return len(barcode)

def _is_valid_interval(barcode: str, block_size: int):
    for index in range(block_size):
        subset = set(barcode[index::block_size])
        subset.discard('?')
        if len(subset) > 1:
            return False
    return True
