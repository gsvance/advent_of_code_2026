import pathlib
import sys
from typing import Final


COLORS_PATTERN: Final[tuple[str, ...]] = ('r', 'o', 'y', 'g', 'b', 'v')
CYCLE_LENGTH: Final[int] = len(COLORS_PATTERN)


def parse_robot_program(robot_program: str) -> list[str]:
    instructions: list[str] = []
    for instruction in robot_program.strip():
        if instruction not in COLORS_PATTERN:
            raise ValueError(f"invalid program instruction: {instruction!r}")
        instructions.append(instruction)
    return instructions


def determine_distance_traveled(instructions: list[str]) -> int:
    position, wrapped_position = 0, 0
    for instruction in instructions:
        position += 1
        wrapped_position += 1
        wrapped_position %= len(COLORS_PATTERN)
        while COLORS_PATTERN[wrapped_position] != instruction:
            position += 1
            wrapped_position += 1
            wrapped_position %= len(COLORS_PATTERN)
    return position


def part_1(file: pathlib.Path) -> None:
    robot_program = file.read_text(encoding='ascii')
    instructions = parse_robot_program(robot_program)
    distance_traveled = determine_distance_traveled(instructions)
    print('part 1:', distance_traveled)


COLORS_PRIORITY: Final[tuple[str, ...]] = tuple(reversed(
    COLORS_PATTERN[1:] + COLORS_PATTERN[:1]
))


def rearrange_program(instructions: list[str]) -> list[str]:
    return sorted(instructions, key=COLORS_PRIORITY.index)


def part_2(file: pathlib.Path) -> None:
    robot_program = file.read_text(encoding='ascii')
    instructions = parse_robot_program(robot_program)
    rearranged_instructions = rearrange_program(instructions)
    distance_traveled = determine_distance_traveled(rearranged_instructions)
    print('part 2:', distance_traveled)


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
