from collections import deque
from collections.abc import Iterator
import itertools as it
import pathlib
import sys
from typing import Final


COLORS: Final[tuple[str, ...]] = ('r', 'o', 'y', 'g', 'b', 'v')
ILLEGIBLE: Final[str] = '?'


def parse_barcodes(list_of_existing_barcodes: str) -> list[str]:
    barcodes: list[str] = []
    for line in list_of_existing_barcodes.strip().splitlines():
        barcode = line.strip()
        for char in barcode:
            if char not in COLORS and char != ILLEGIBLE:
                raise ValueError(f'unexpected character in barcode: {char!r}')
        barcodes.append(barcode)
    return barcodes


def all_instructions_options(length: int) -> Iterator[str]:
    for instructions_tuple in it.product(COLORS, repeat=length):
        yield ''.join(instructions_tuple)


def instructions_generate_barcode(instructions: str, barcode: str) -> bool:
    for index, barcode_char in enumerate(barcode):
        if barcode_char == ILLEGIBLE:
            continue
        wrapped_index = index % len(instructions)
        if barcode_char != instructions[wrapped_index]:
            return False
    return True


SENTINEL: Final[str] = 'SENTINEL'


def count_required_instructions(barcodes: list[str]) -> int:
    max_barcode_length = max(len(barcode) for barcode in barcodes)
    barcode_queue: deque[str] = deque(barcodes)
    required_instructions = 0

    for number_of_instructions in range(1, max_barcode_length + 1):
        for instructions in all_instructions_options(number_of_instructions):
            barcode_queue.append(SENTINEL)
            while barcode_queue[0] != SENTINEL:
                barcode = barcode_queue.popleft()
                if instructions_generate_barcode(instructions, barcode):
                    required_instructions += number_of_instructions
                else:
                    barcode_queue.append(barcode)
            assert barcode_queue.popleft() == SENTINEL
            if len(barcode_queue) == 0:
                return required_instructions

    raise RuntimeError('failed to successfully generate all barcodes')


def part_1(file: pathlib.Path) -> None:
    list_of_existing_barcodes = file.read_text(encoding='ascii')
    barcodes = parse_barcodes(list_of_existing_barcodes)
    required_instructions = count_required_instructions(barcodes)
    print('part 1:', required_instructions)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
