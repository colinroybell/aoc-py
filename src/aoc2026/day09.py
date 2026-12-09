from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d


class Run_2026_09(DayBase):
    YEAR = "2026"
    DAY = "09"


def try_update(grid, pos):
    pos_neighbours = {"^": ".|F7", ">": ".-7J", "v": ".|LJ", "<": ".-FL"}
    traces = {"^v": "|", "><": "-", ">v": "F", "v<": "7", "^>": "L", "^<": "J"}
    pos_connections = ""
    def_connections = ""
    for dir in "^>v<":
        nb = pos.move_y_flipped(dir)
        nb_trace = grid.get(nb)
        if nb_trace and nb_trace in pos_neighbours[dir]:
            pos_connections += dir
            if nb_trace != ".":
                def_connections += dir
    if len(def_connections) == 2:
        print("Setting", pos, "to", traces[def_connections])
        grid.set(pos, traces[def_connections])
        return True
    if len(pos_connections) == 2:
        print("Setting", pos, "to", traces[pos_connections])
        grid.set(pos, traces[pos_connections])
        return True
    return False


def part_a(input, part="a"):
    grid = Grid2d()
    (width, height) = grid.read_from_file_strings(input)

    queue = []
    for y in range(height):
        for x in range(width):
            pos = Vec2d(x, y)
            if grid.get(pos) == ".":
                queue.append(pos)

    while queue:
        pos = queue.pop()
        if grid.get(pos) == ".":
            update = try_update(grid, pos)
            if update:
                nbs = pos.get_adjacent_orthogonal()
                for n in nbs:
                    if grid.get(n):
                        queue.append(n)

    print(grid.to_string_as_characters(width, height))

    scores = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    total = 0
    for y in range(height):
        for x in range(width):
            mul = x * 1000 + y + 1
            total += scores[grid.get(Vec2d(x, y))] * mul

    return total


# For part B we need to maintain a second data structure indicating the path through everything. Can force extra connections if we know we cannot connect up two ends of the same segment.


def part_b(input):
    return part_a(input, part="b")


if __name__ == "__main__":
    Run_2026_09().run_cmdline()
