from dataclasses import dataclass
import pathlib
import re
import sys
from typing import Final, Self


@dataclass(frozen=True, match_args=False, slots=True)
class Coords:
    x: int
    y: int

    def __str__(self) -> str:
        return f'{self.x},{self.y}'

    def __add__(self, other: Self) -> Self:
        return self.__class__(self.x + other.x, self.y + other.y)


@dataclass(frozen=True, match_args=False, slots=True)
class AbsoluteLocation:
    name: str
    coords: Coords


@dataclass(frozen=True, match_args=False, slots=True)
class RelativeLocation:
    name: str
    offset_vector: Coords
    referenced_name: str


@dataclass(frozen=True, match_args=False, slots=True)
class BetweenLocation:
    name: str
    referenced_name_1: str
    referenced_name_2: str


type Location = AbsoluteLocation | RelativeLocation | BetweenLocation


NAME_PATTERN_STR: Final[str] = r'([A-Z]+)'
INT_PATTERN_STR: Final[str] = r'([-+]?\d+)'
COORDS_PATTERN_STR: Final[str] = INT_PATTERN_STR + ',' + INT_PATTERN_STR


ABSOLUTE_LOCATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    NAME_PATTERN_STR + ' is at ' + COORDS_PATTERN_STR
)
RELATIVE_LOCATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    NAME_PATTERN_STR + ' is ' + COORDS_PATTERN_STR
    + ' from ' + NAME_PATTERN_STR
)
BETWEEN_LOCATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    NAME_PATTERN_STR + ' is between ' + NAME_PATTERN_STR
    + ' and ' + NAME_PATTERN_STR
)


def parse_location_instructions(
    location_instructions: str,
) -> dict[str, Location]:
    locations: dict[str, Location] = {}

    for line in location_instructions.strip().splitlines():
        instruction = line.strip()

        absolute_match = ABSOLUTE_LOCATION_PATTERN.fullmatch(instruction)
        if absolute_match is not None:
            name, x, y = absolute_match.groups()
            coords = Coords(int(x), int(y))
            locations[name] = AbsoluteLocation(name, coords)
            continue

        relative_match = RELATIVE_LOCATION_PATTERN.fullmatch(instruction)
        if relative_match is not None:
            name, delta_x, delta_y, referenced_name = relative_match.groups()
            offset_vector = Coords(int(delta_x), int(delta_y))
            locations[name] = RelativeLocation(
                name, offset_vector, referenced_name
            )
            continue

        between_match = BETWEEN_LOCATION_PATTERN.fullmatch(instruction)
        if between_match is not None:
            name, referenced_name_1, referenced_name_2 = between_match.groups()
            locations[name] = BetweenLocation(
                name, referenced_name_1, referenced_name_2
            )
            continue

        raise ValueError(f'failed to parse instruction: {instruction!r}')

    return locations


def compute_coords_exactly_between(
    coords_1: Coords, coords_2: Coords,
) -> Coords:
    middle_x, remainder_x = divmod(coords_1.x + coords_2.x, 2)
    middle_y, remainder_y = divmod(coords_1.y + coords_2.y, 2)
    if remainder_x != 0 or remainder_y != 0:
        raise ValueError('coords exactly between are not integers')
    return Coords(middle_x, middle_y)


def determine_coords(locations: dict[str, Location], name: str) -> Coords:
    location = locations[name]

    if isinstance(location, AbsoluteLocation):
        return location.coords

    if isinstance(location, RelativeLocation):
        referenced_coords = determine_coords(
            locations, location.referenced_name
        )
        coords = referenced_coords + location.offset_vector
        locations[name] = AbsoluteLocation(location.name, coords)
        return coords

    if isinstance(location, BetweenLocation):
        referenced_coords_1 = determine_coords(
            locations, location.referenced_name_1
        )
        referenced_coords_2 = determine_coords(
            locations, location.referenced_name_2
        )
        coords = compute_coords_exactly_between(
            referenced_coords_1, referenced_coords_2
        )
        locations[name] = AbsoluteLocation(name, coords)
        return coords

    assert False, 'unknown type of location object'


SHOVEL_NAME: Final[str] = 'SHOVEL'


def part_1(file: pathlib.Path) -> None:
    location_instructions = file.read_text(encoding='ascii')
    locations = parse_location_instructions(location_instructions)
    shovel_coords = determine_coords(locations, SHOVEL_NAME)
    print('part 1:', shovel_coords)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
