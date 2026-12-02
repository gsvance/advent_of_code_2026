import pathlib
import sys
from typing import Final


CYCLE: Final[str] = 'roygbv'


def part_1(file: pathlib.Path) -> None:
    program = file.read_text(encoding='ascii').strip()
    position = 0
    modded_position = 0
    for instruction in program:
        position += 1
        modded_position = (modded_position + 1) % len(CYCLE)
        while CYCLE[modded_position] != instruction:
            position += 1
            modded_position = (modded_position + 1) % len(CYCLE)
    print('part 1:', position)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
