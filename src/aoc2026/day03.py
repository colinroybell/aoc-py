from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d


class Run_2026_03(DayBase):
    YEAR = "2026"
    DAY = "03"


def part_a(input, part="a"):
    grid = Grid2d()
    count = 0
    (width, height) = grid.read_from_file_strings(input)
    for y in range(height):
        for x in range(width):
            pos = Vec2d(x, y)
            if grid.get(pos) == "#":
                for xx in range(x + 1, width):
                    if part == "a":
                        # just look at this row
                        max_height = y
                    else:
                        max_height = height
                    for yy in range(y, max_height + 1):
                        pos2 = Vec2d(xx, yy)
                        diff = pos2 - pos
                        if grid.get(pos2) == "#":
                            diff2 = diff.rotate_clockwise()
                            if (
                                grid.get(pos + diff2) == "#"
                                and grid.get(pos + diff + diff2) == "#"
                            ):
                                count += 1
    return count


def part_b(input):
    return part_a(input, part="b")


if __name__ == "__main__":
    Run_2026_03().run_cmdline()
