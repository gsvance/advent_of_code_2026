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


PRIORITY: Final[str] = CYCLE[1:] + CYCLE[0]


def part_2(file: pathlib.Path) -> None:
    program = file.read_text(encoding='ascii').strip()
    rearranged_program = ''.join(
        sorted(program, key=PRIORITY.index, reverse=True)
    )
    position = 0
    modded_position = 0
    for instruction in rearranged_program:
        position += 1
        modded_position = (modded_position + 1) % len(CYCLE)
        while CYCLE[modded_position] != instruction:
            position += 1
            modded_position = (modded_position + 1) % len(CYCLE)
    print('part 2:', position)


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
