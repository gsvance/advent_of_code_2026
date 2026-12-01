from collections import Counter
import math
import pathlib
import sys
from typing import Final


def parse_container_ids(list_of_container_ids: str) -> list[int]:
    return [int(id_str) for id_str in list_of_container_ids.strip().split()]


HOW_MANY_MOST_COMMON: Final[int] = 3


def find_most_common_ids(container_ids: list[int]) -> list[int]:
    id_counter = Counter(container_ids)
    most_common = id_counter.most_common(HOW_MANY_MOST_COMMON)
    return [container_id for container_id, _count in most_common]


def part_1(file: pathlib.Path) -> None:
    list_of_container_ids = file.read_text(encoding='ascii')
    container_ids = parse_container_ids(list_of_container_ids)
    most_common_ids = find_most_common_ids(container_ids)
    print('part 1:', math.prod(most_common_ids))


HOW_MANY_LEAST_COMMON: Final[int] = 3


def find_least_common_ids(container_ids: list[int]) -> list[int]:
    id_counter = Counter(container_ids)
    most_common = id_counter.most_common()
    least_common = most_common[-HOW_MANY_LEAST_COMMON:]
    return [container_id for container_id, _count in least_common]


def part_2(file: pathlib.Path) -> None:
    list_of_container_ids = file.read_text(encoding='ascii')
    container_ids = parse_container_ids(list_of_container_ids)
    least_common_ids = find_least_common_ids(container_ids)
    print('part 2:', math.prod(least_common_ids))


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
