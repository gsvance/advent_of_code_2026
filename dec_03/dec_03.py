from dataclasses import dataclass
import pathlib
import sys
from typing import Final, Self


@dataclass(frozen=True, match_args=False, slots=True)
class Point:
    r: int
    c: int

    def shift_by(self, *, dr: int = 0, dc: int = 0) -> Self:
        return self.__class__(self.r + dr, self.c + dc)


TREE: Final[str] = '#'
GROUND: Final[str] = '.'


def parse_tree_map(tree_map: str) -> set[Point]:
    trees: set[Point] = set()
    for r, line in enumerate(tree_map.strip().splitlines()):
        for c, char in enumerate(line.strip()):
            if char == GROUND:
                continue
            if char != TREE:
                raise ValueError(f'invalid character in tree map: {char!r}')
            trees.add(Point(r, c))
    return trees


def compute_side_length_limit(trees: set[Point]) -> int:
    if not trees:
        raise ValueError('can\'t compute side length limit without any trees')
    trees_iterator = iter(trees)

    first_tree = next(trees_iterator)
    smallest_r, largest_r = first_tree.r, first_tree.r
    smallest_c, largest_c = first_tree.c, first_tree.c

    for other_tree in trees_iterator:
        smallest_r = min(smallest_r, other_tree.r)
        largest_r = max(largest_r, other_tree.r)
        smallest_c = min(smallest_c, other_tree.c)
        largest_c = max(largest_c, other_tree.c)

    return max(largest_r - smallest_r, largest_c - smallest_c)


def count_squares(trees: set[Point]) -> int:
    side_length_limit = compute_side_length_limit(trees)
    count = 0
    for upper_left_corner in trees:
        for side_length in range(1, side_length_limit + 1):
            lower_left_corner = upper_left_corner.shift_by(dr=side_length)
            if lower_left_corner not in trees:
                continue
            upper_right_corner = upper_left_corner.shift_by(dc=side_length)
            if upper_right_corner not in trees:
                continue
            lower_right_corner = lower_left_corner.shift_by(dc=side_length)
            if lower_right_corner not in trees:
                continue
            count += 1
    return count


def part_1(file: pathlib.Path) -> None:
    tree_map = file.read_text(encoding='ascii')
    trees = parse_tree_map(tree_map)
    squares = count_squares(trees)
    print('part 1:', squares)


def count_rotated_squares(trees: set[Point]) -> int:
    width_or_height_limit = compute_side_length_limit(trees)
    length_pairs: list[tuple[int, int]] = []
    for length_a in range(1, width_or_height_limit + 1):
        for length_b in range(1, width_or_height_limit + 1):
            if length_a + length_b <= width_or_height_limit:
                length_pairs.append((length_a, length_b))

    count = 0
    for top_corner in trees:
        for length_a, length_b in length_pairs:
            left_corner = top_corner.shift_by(dr=length_a, dc=-length_b)
            if left_corner not in trees:
                continue
            right_corner = top_corner.shift_by(dr=length_b, dc=length_a)
            if right_corner not in trees:
                continue
            bottom_corner = left_corner.shift_by(dr=length_b, dc=length_a)
            if bottom_corner not in trees:
                continue
            count += 1
    return count


def part_2(file: pathlib.Path) -> None:
    tree_map = file.read_text(encoding='ascii')
    trees = parse_tree_map(tree_map)
    squares = count_squares(trees)
    squares += count_rotated_squares(trees)
    print('part 2:', squares)


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
