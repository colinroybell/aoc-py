from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d


class Run_2026_14(DayBase):
    YEAR = "2026"
    DAY = "14"
    PREFIX = "ec"


def part_1(input):
    grid = Grid2d()
    (width, height) = grid.read_from_file_strings(input)
    count = 0
    for x in range(-1, width):
        for y in range(-1, height):
            c = grid.get(Vec2d(x, y))
            if grid.get(Vec2d(x + 1, y)) != c:
                count += 1
            if grid.get(Vec2d(x, y + 1)) != c:
                count += 1
    return count


def part_2(input):
    assert 0, "not implemented"


def part_3(input):
    assert 0, "not implemented"


if __name__ == "__main__":
    Run_2026_14().run_cmdline()
