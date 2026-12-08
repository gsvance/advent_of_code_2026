import enum
import functools
import operator
import pathlib
import sys
from typing import Final, Self


class ButtonVariety(enum.Enum):
    APPEND = enum.auto()
    MULTIPLY = enum.auto()
    DIVIDE = enum.auto()
    REPLACE = enum.auto()
    OCTAL = enum.auto()
    BACKSPACE = enum.auto()


MULTIPLY_SYMBOL: Final[str] = '*'
DIVIDE_SYMBOL: Final[str] = '/'
REPLACE_SYMBOL: Final[str] = '->'
OCTAL_SYMBOL: Final[str] = 'oct'
BACKSPACE_SYMBOL: Final[str] = 'bksp'

LEFT_FRAME: Final[str] = '['
RIGHT_FRAME: Final[str] = ']'


class Button:

    __slots__ = ('variety', 'numbers')

    def __init__(
        self, variety: ButtonVariety, numbers: tuple[int, ...] = (),
    ) -> None:
        self.variety: ButtonVariety = variety
        self.numbers: tuple[int, ...] = numbers

    @classmethod
    def parse(cls, button_string: str) -> Self:
        text = button_string.strip().lstrip(LEFT_FRAME).rstrip(RIGHT_FRAME)
        if text == OCTAL_SYMBOL:
            return cls(ButtonVariety.OCTAL)
        if text == BACKSPACE_SYMBOL:
            return cls(ButtonVariety.BACKSPACE)
        if text.startswith(MULTIPLY_SYMBOL):
            number = int(text.removeprefix(MULTIPLY_SYMBOL))
            return cls(ButtonVariety.MULTIPLY, (number,))
        if text.startswith(DIVIDE_SYMBOL):
            number = int(text.removeprefix(DIVIDE_SYMBOL))
            return cls(ButtonVariety.DIVIDE, (number,))
        if REPLACE_SYMBOL in text:
            number_a, number_b = map(int, text.split(REPLACE_SYMBOL))
            return cls(ButtonVariety.REPLACE, (number_a, number_b))
        number = int(text)
        return cls(ButtonVariety.APPEND, (number,))

    def __repr__(self) -> str:
        parts: list[str] = []
        parts.append(LEFT_FRAME)
        match self.variety:
            case ButtonVariety.APPEND:
                number, = self.numbers
                parts.append(str(number))
            case ButtonVariety.MULTIPLY:
                number, = self.numbers
                parts.extend([MULTIPLY_SYMBOL, str(number)])
            case ButtonVariety.DIVIDE:
                number, = self.numbers
                parts.extend([DIVIDE_SYMBOL, str(number)])
            case ButtonVariety.REPLACE:
                number_a, number_b = self.numbers
                parts.extend([str(number_a), REPLACE_SYMBOL, str(number_b)])
            case ButtonVariety.OCTAL:
                parts.append(OCTAL_SYMBOL)
            case ButtonVariety.BACKSPACE:
                parts.append(BACKSPACE_SYMBOL)
            case _:
                assert False, 'illegal button variety'
        parts.append(RIGHT_FRAME)
        return ''.join(parts)

    def press_for(self, displayed: int) -> int:
        match self.variety:
            case ButtonVariety.APPEND:
                number, = self.numbers
                return 10 * displayed + number
            case ButtonVariety.MULTIPLY:
                number, = self.numbers
                return displayed * number
            case ButtonVariety.DIVIDE:
                number, = self.numbers
                return displayed // number
            case ButtonVariety.REPLACE:
                number_a, number_b = self.numbers
                new_string = str(displayed).replace(
                    str(number_a), str(number_b)
                )
                return int(new_string)
            case ButtonVariety.OCTAL:
                return int(oct(displayed).removeprefix('0o'))
            case ButtonVariety.BACKSPACE:
                return displayed // 10
            case _:
                assert False, 'illegal button variety'


def parse_microwave_buttons(available_buttons: str) -> list[Button]:
    buttons: list[Button] = []
    for button_string in available_buttons.strip().split():
        button = Button.parse(button_string)
        buttons.append(button)
    return buttons


def find_obtainable_numbers(
    buttons: list[Button], max_presses: int,
) -> set[int]:
    if max_presses < 0:
        raise ValueError('max number of presses cannot be negative')

    number_sets_by_presses = [{0}]

    for i in range(1, max_presses + 1):
        number_sets_by_presses.append(set())
        previous_set = number_sets_by_presses[-2]
        current_set = number_sets_by_presses[-1]
        for number in previous_set:
            for button in buttons:
                new_number = button.press_for(number)
                current_set.add(new_number)
        for j in range(i):
            current_set -= number_sets_by_presses[j]

    set_union = functools.reduce(operator.or_, number_sets_by_presses)
    return set_union


def part_1(file: pathlib.Path) -> None:
    available_buttons = file.read_text(encoding='ascii')
    buttons = parse_microwave_buttons(available_buttons)
    obtainable_numbers = find_obtainable_numbers(buttons, max_presses=3)
    print('part 1:', sum(obtainable_numbers))


def find_every_obtainable_number(
    buttons: list[Button], max_digits: int,
) -> set[int]:
    if max_digits < 1:
        raise ValueError('max number of digits cannot be less than 1')

    number_sets_by_presses = [{0}]

    while len(number_sets_by_presses[-1]) > 0:
        number_sets_by_presses.append(set())
        previous_set = number_sets_by_presses[-2]
        current_set = number_sets_by_presses[-1]
        for number in previous_set:
            for button in buttons:
                new_number = button.press_for(number)
                if new_number < 10 ** max_digits:
                    current_set.add(new_number)
        for j in range(len(number_sets_by_presses) - 1):
            current_set -= number_sets_by_presses[j]

    set_union = functools.reduce(operator.or_, number_sets_by_presses)
    return set_union


def part_2(file: pathlib.Path) -> None:
    available_buttons = file.read_text(encoding='ascii')
    buttons = parse_microwave_buttons(available_buttons)
    obtainable_numbers = find_every_obtainable_number(buttons, max_digits=4)
    print('part 2:', sum(obtainable_numbers))


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
