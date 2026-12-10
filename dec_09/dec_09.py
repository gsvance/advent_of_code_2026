from collections.abc import Iterator
from dataclasses import dataclass
import enum
import pathlib
import sys
from typing import Final, Self


class Tile(enum.Enum):
    OBSTRUCTION = '#'
    DAMAGED = '.'
    VERTICAL = '|'
    HORIZONTAL = '-'
    BELOW_RIGHT = 'F'
    BELOW_LEFT = '7'
    ABOVE_RIGHT = 'L'
    ABOVE_LEFT = 'J'


class Direction(enum.Enum):
    BELOW = enum.auto()
    ABOVE = enum.auto()
    RIGHT = enum.auto()
    LEFT = enum.auto()


OPPOSITE_DIRECTION: Final[dict[Direction, Direction]] = {
    Direction.BELOW: Direction.ABOVE,
    Direction.ABOVE: Direction.BELOW,
    Direction.RIGHT: Direction.LEFT,
    Direction.LEFT: Direction.RIGHT,
}


def invert_dict[K, V](forward: dict[K, V]) -> dict[V, K]:
    inverted: dict[V, K] = {}
    for key, value in forward.items():
        if value in inverted:
            raise ValueError(f'forward dict has a repeat value: {value!r}')
        inverted[value] = key
    return inverted


CONNECTING_DIRECTIONS: Final[dict[Tile, frozenset[Direction]]] = {
    Tile.OBSTRUCTION: frozenset([]),
    Tile.DAMAGED: frozenset(
        [Direction.BELOW, Direction.ABOVE, Direction.RIGHT, Direction.LEFT]
    ),
    Tile.VERTICAL: frozenset([Direction.BELOW, Direction.ABOVE]),
    Tile.HORIZONTAL: frozenset([Direction.RIGHT, Direction.LEFT]),
    Tile.BELOW_RIGHT: frozenset([Direction.BELOW, Direction.RIGHT]),
    Tile.BELOW_LEFT: frozenset([Direction.BELOW, Direction.LEFT]),
    Tile.ABOVE_RIGHT: frozenset([Direction.ABOVE, Direction.RIGHT]),
    Tile.ABOVE_LEFT: frozenset([Direction.ABOVE, Direction.LEFT]),
}
CONNECTING_TILE: Final[dict[frozenset[Direction], Tile]] = invert_dict(
    CONNECTING_DIRECTIONS
)


@dataclass(frozen=True, match_args=False, slots=True)
class Point:
    r: int
    c: int

    def get_adjacent(self, direction: Direction) -> Self:
        match direction:
            case Direction.BELOW:
                return self.__class__(self.r + 1, self.c)
            case Direction.ABOVE:
                return self.__class__(self.r - 1, self.c)
            case Direction.RIGHT:
                return self.__class__(self.r, self.c + 1)
            case Direction.LEFT:
                return self.__class__(self.r, self.c - 1)
            case _:
                assert False, 'unreachable direction value'


TILE_BASE_PRINTING_TIME: Final[dict[Tile, int]] = {
    Tile.OBSTRUCTION: 0,
    Tile.DAMAGED: 0,
    Tile.VERTICAL: 2,
    Tile.HORIZONTAL: 3,
    Tile.BELOW_RIGHT: 5,
    Tile.BELOW_LEFT: 7,
    Tile.ABOVE_RIGHT: 11,
    Tile.ABOVE_LEFT: 13,
}


def get_position_factor(point: Point) -> int:
    return 1 + 1 * point.r + 1000 * point.c


class Mainboard:

    def __init__(self, rows: list[list[Tile]]) -> None:
        self.row_count: int = len(rows)
        row_lengths: set[int] = set()
        for row in rows:
            row_lengths.add(len(row))
        if len(row_lengths) != 1:
            raise ValueError('inconsistent number of mainboard columns')
        self.column_count: int = row_lengths.pop()
        self.rows: list[list[Tile]] = rows

    @classmethod
    def parse(cls, sketch: str) -> Self:
        rows: list[list[Tile]] = []
        for line in sketch.strip().splitlines():
            rows.append([Tile(char) for char in line.strip()])
        return cls(rows)

    def get_tile(self, point: Point) -> Tile:
        if not 0 <= point.r < self.row_count:
            return Tile.OBSTRUCTION
        if not 0 <= point.c < self.column_count:
            return Tile.OBSTRUCTION
        return self.rows[point.r][point.c]

    def set_tile(self, point: Point, tile: Tile) -> None:
        self.rows[point.r][point.c] = tile

    def iter_points(self) -> Iterator[Point]:
        for r in range(self.row_count):
            for c in range(self.column_count):
                yield Point(r, c)

    def __str__(self) -> str:
        lines: list[str] = []
        for row in self.rows:
            chars: list[str] = []
            for tile in row:
                chars.append(tile.value)
            lines.append(''.join(chars))
        return '\n'.join(lines)

    def run_one_deduction_pass(self) -> int:
        change_tally = 0
        for point in self.iter_points():
            if self.get_tile(point) != Tile.DAMAGED:
                continue
            connecting_directions: set[Direction] = set()
            damaged_directions: set[Direction] = set()
            for direction, opposite_direction in OPPOSITE_DIRECTION.items():
                adjacent_point = point.get_adjacent(direction)
                adjacent_tile = self.get_tile(adjacent_point)
                if opposite_direction in CONNECTING_DIRECTIONS[adjacent_tile]:
                    connecting_directions.add(direction)
                if adjacent_tile == Tile.DAMAGED:
                    damaged_directions.add(direction)
            if len(connecting_directions) > 2:
                connecting_directions -= damaged_directions
            if len(connecting_directions) != 2:
                continue
            new_tile = CONNECTING_TILE[frozenset(connecting_directions)]
            self.set_tile(point, new_tile)
            change_tally += 1
        return change_tally

    def deduce_trace_shapes(self) -> None:
        tiles_modified = self.run_one_deduction_pass()
        while tiles_modified > 0:
            tiles_modified = self.run_one_deduction_pass()

    def compute_printing_time(self) -> int:
        total_time = 0
        for point in self.iter_points():
            tile = self.get_tile(point)
            base_time = TILE_BASE_PRINTING_TIME[tile]
            position_factor = get_position_factor(point)
            total_time += base_time * position_factor
        return total_time


def part_1(file: pathlib.Path) -> None:
    quick_mainboard_sketch = file.read_text(encoding='ascii')
    mainboard = Mainboard.parse(quick_mainboard_sketch)
    mainboard.deduce_trace_shapes()
    printing_time = mainboard.compute_printing_time()
    print('part 1:', printing_time)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
