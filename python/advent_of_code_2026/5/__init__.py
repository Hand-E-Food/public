from itertools import product


class Button:
    def press(self, value: str) -> str:
        raise NotImplementedError()

class AddDigit(Button):
    def __init__(self, a: str):
        self.a = a

    def press(self, value: str) -> str:
        return self.a if value == '0' else value + self.a

class Multiply(Button):
    def __init__(self, a: str) -> None:
        self.a = int(a)

    def press(self, value: str) -> str:
        return str(int(value) * self.a)

class Divide(Button):
    def __init__(self, a: str) -> None:
        self.a = int(a)

    def press(self, value: str) -> str:
        return str(int(value) // self.a)

class Replace(Button):
    def __init__(self, a: str, b: str) -> None:
        self.a = a
        self.b = b

    def press(self, value: str) -> str:
        return value.replace(self.a, self.b)

class Octal(Button):
    def press(self, value: str) -> str:
        return f'{int(value):o}'

class Backspace(Button):
    def press(self, value: str) -> str:
        return '0' if len(value) <= 1 else value[:-1]

def solve_part_1(input_text: str) -> int:
    buttons = _get_buttons(input_text)
    values: set[str] = set()
    for sequence in product(buttons, repeat=3):
        value = '0'
        for button in sequence:
            value = button.press(value)
        values.add(value)
    return sum(int(value) for value in values)

def solve_part_2(input_text: str) -> int:
    buttons = _get_buttons(input_text)
    all_values = {'0'}
    new_values = {'0'}
    while new_values:
        value = new_values.pop()
        for button in buttons:
            result = button.press(value)
            if len(result) > 4 or result in all_values:
                continue
            all_values.add(result)
            new_values.add(result)
    return sum(int(value) for value in all_values)

def _get_buttons(input_text: str) -> list[Button]:
    return [_get_button(token) for token in input_text.split(' ')]

def _get_button(token: str) -> Button:
    token = token[1:-1]
    if token == 'oct':
        return Octal()
    if token == 'bksp':
        return Backspace()
    if token.startswith('*'):
        return Multiply(token[1:])
    if token.startswith('/'):
        return Divide(token[1:])
    parts = token.split('->')
    if len(parts) == 1:
        return AddDigit(*parts)
    return Replace(*parts)
