import pathlib
import sys


def parse_seed_and_parameters(
    seed_and_parameters: str,
) -> tuple[str, int, int]:
    seed_line, start_line, length_line = (
        seed_and_parameters.strip().splitlines()
    )
    seed = seed_line.strip().removeprefix('Seed: ')
    start = int(start_line.strip().removeprefix('Password start: '))
    length = int(length_line.strip().removeprefix('Password length: '))
    return seed, start, length


def extract_substring(string: str, start: int, length: int) -> str:
    begin_index = start - 1
    end_index = begin_index + length
    if begin_index < 0 or end_index > len(string):
        raise IndexError('tried to extract substring out of bounds')
    return string[begin_index:end_index]


def generate_password(seed: str, start: int, length: int) -> str:
    string = seed
    n = 0
    while True:
        try:
            return extract_substring(string, start, length)
        except IndexError:
            n += 1
            letters = extract_substring(string, n, n)
            string += letters[::-1]


def part_1(file: pathlib.Path) -> None:
    seed_and_parameters = file.read_text(encoding='ascii')
    seed, start, length = parse_seed_and_parameters(seed_and_parameters)
    password = generate_password(seed, start, length)
    print('part 1:', password)


def part_2(file: pathlib.Path) -> None:
    file.read_text(encoding='ascii')
    print('part 2:', )


if __name__ == '__main__':
    _, arg_1 = sys.argv
    arg_1_path = pathlib.Path(arg_1)
    part_1(arg_1_path)
    part_2(arg_1_path)
