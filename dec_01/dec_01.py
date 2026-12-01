from collections import Counter
import math
import pathlib
import sys
from typing import Final


HOW_MANY_MOST_OFTEN: Final[int] = 3


def part_1(file: pathlib.Path) -> None:
    list_of_container_ids = file.read_text(encoding='ascii')
    container_ids = [int(x) for x in list_of_container_ids.strip().split()]
    id_counter = Counter(container_ids)
    most_often_ids = [
        container_id for container_id, _id_count
        in id_counter.most_common(HOW_MANY_MOST_OFTEN)
    ]
    print('part 1:', math.prod(most_often_ids))


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
