import pathlib
import sys
from typing import Final, Self


INNER_LIGHT_CONNECTIONS_COUNT: Final[int] = 4


class Lights:

    __slots__ = ('graph',)

    def __init__(self) -> None:
        self.graph: dict[int, set[int]] = {}

    def add_light(self, light_id: int) -> None:
        if light_id not in self.graph:
            self.graph[light_id] = set()

    def add_connection(self, light_id_1: int, light_id_2: int) -> None:
        self.add_light(light_id_1)
        self.add_light(light_id_2)
        self.graph[light_id_1].add(light_id_2)
        self.graph[light_id_2].add(light_id_1)

    @classmethod
    def parse(cls, instructions: str) -> Self:
        lights = cls()
        for line in instructions.strip().splitlines():
            left_part, right_part = line.split('-')
            light_id = int(left_part)
            connected_light_ids = [int(s) for s in right_part.split(',')]
            lights.add_light(light_id)
            for connected_light_id in connected_light_ids:
                lights.add_connection(light_id, connected_light_id)
        return lights

    @property
    def lights_count(self) -> int:
        return len(self.graph)

    def delete_light(self, light_id: int) -> None:
        connected_light_ids = self.graph[light_id]
        for connected_light_id in connected_light_ids:
            self.graph[connected_light_id].remove(light_id)
        del self.graph[light_id]

    def delete_outer_lights(self) -> None:
        to_be_deleted: set[int] = set()
        for light_id, connected_light_ids in self.graph.items():
            if len(connected_light_ids) < INNER_LIGHT_CONNECTIONS_COUNT:
                to_be_deleted.add(light_id)
        for light_id in to_be_deleted:
            self.delete_light(light_id)

    def only_remaining_light(self) -> int:
        if self.lights_count != 1:
            raise IndexError('failed to get the only remaining light')
        return next(iter(self.graph.keys()))


def part_1(file: pathlib.Path) -> None:
    instruction_manual = file.read_text(encoding='ascii')
    lights_grid = Lights.parse(instruction_manual)
    while lights_grid.lights_count > 1:
        lights_grid.delete_outer_lights()
    middle_light = lights_grid.only_remaining_light()
    print('part 1:', middle_light)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
