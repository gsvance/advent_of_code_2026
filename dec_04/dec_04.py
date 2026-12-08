from collections.abc import Iterable
import pathlib
import sys
from typing import Final


COLORS: Final[tuple[str, ...]] = ('r', 'o', 'y', 'g', 'b', 'v')
ILLEGIBLE: Final[str] = '?'


def parse_barcodes(barcodes_text: str) -> list[str]:
    barcodes: list[str] = []
    for line in barcodes_text.strip().splitlines():
        barcode = line.strip()
        for char in barcode:
            if char not in COLORS and char != ILLEGIBLE:
                raise ValueError(f'unexpected character in barcode: {char!r}')
        barcodes.append(barcode)
    return barcodes


def get_sole_element[T](iterable: Iterable[T]) -> T:
    iterable_as_list = list(iterable)
    if len(iterable_as_list) == 0:
        raise ValueError('iterable contains no elements')
    if len(iterable_as_list) > 1:
        raise ValueError('iterable contains more than one element')
    return iterable_as_list[0]


def try_determining_instructions(
    barcode: str, instructions_count: int,
) -> str | None:
    color_options: list[set[str]] = [set() for _ in range(instructions_count)]
    for i, color in enumerate(barcode):
        wrapped_index = i % instructions_count
        color_options[wrapped_index].add(color)

    instructions: list[str] = []

    for color_set in color_options:
        if len(color_set) > 2:
            return None
        if len(color_set) > 1 and ILLEGIBLE not in color_set:
            return None
        if color_set == {ILLEGIBLE}:
            instructions.append(next(iter(COLORS)))
            continue
        if ILLEGIBLE in color_set:
            instructions.append(get_sole_element(color_set - {ILLEGIBLE}))
            continue
        instructions.append(get_sole_element(color_set))

    return ''.join(instructions)


def find_fewest_instructions_required(barcode: str) -> int:
    for number_of_instructions in range(1, len(barcode) + 1):
        instructions = try_determining_instructions(
            barcode, number_of_instructions
        )
        if instructions is not None:
            return number_of_instructions
    raise RuntimeError(
        f'failed to find any instructions to generate barcode: {barcode!r}'
    )


def part_1(file: pathlib.Path) -> None:
    list_of_existing_barcodes = file.read_text(encoding='ascii')
    barcodes = parse_barcodes(list_of_existing_barcodes)
    instructions_required = [
        find_fewest_instructions_required(barcode) for barcode in barcodes
    ]
    print('part 1:', sum(instructions_required))


def part_2(file: pathlib.Path) -> None:
    list_of_big_barcode_parts = file.read_text(encoding='ascii')
    constituent_barcodes = parse_barcodes(list_of_big_barcode_parts)
    big_barcode = ''.join(constituent_barcodes)
    instructions_required = find_fewest_instructions_required(big_barcode)
    print('part 2:', instructions_required)


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
