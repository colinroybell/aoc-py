from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d, opposite_direction
from queue import PriorityQueue


class Run_2026_12(DayBase):
    YEAR = "2026"
    DAY = "12"


def compute_paths(grids, cache, room, side, level, size):
    if (room, side, level) in cache:
        return cache[(room, side, level)]
    paths = {}
    found = set()
    if side == ">":
        start = [(Vec2d(-1, n), None, ">") for n in range(size)]
    elif side == "v":
        start = [(Vec2d(n, -1), None, "v") for n in range(size)]
    elif side == "<":
        start = [(Vec2d(size, n), None, "<") for n in range(size)]
    else:
        start = [(Vec2d(n, size), None, "^") for n in range(size)]

    for n, state in enumerate(start):
        queue = PriorityQueue()
        queue.put((0, state))
        while not queue.empty():
            t, state = queue.get()
            if state in found:
                continue
            found.add(state)
            (pos, sub, dir) = state
            next_pos = pos.move_y_flipped(dir)
            grid_choice = 0
            if level > 0:
                grid_choice = 1
            next_square = grids[room][grid_choice].get(next_pos)
            if next_square == "#":
                pass
            elif next_square == ".":
                for d in ">v<^":
                    if d == opposite_direction(dir):
                        continue
                    next_state = (next_pos, None, d)
                    queue.put((t + 1, next_state))
            elif next_square == None:
                # Found a way out
                if next_pos.x == size:
                    # side 0
                    paths[(n, ">", next_pos.y)] = t
                elif next_pos.y == size:
                    # side 1
                    paths[(n, "v", next_pos.x)] = t
                elif next_pos.x == -1:
                    # side 2
                    paths[(n, "<", next_pos.y)] = t
                elif next_pos.y == -1:
                    # side 2
                    paths[(n, "^", next_pos.x)] = t
            else:
                next_square_paths = compute_paths(
                    grids, cache, next_square, dir, level - 1, size
                )
                for p, length in next_square_paths.items():
                    (in_pos, out_dir, out_pos) = p
                    if sub == None or sub == in_pos:
                        next_state = (next_pos, out_pos, out_dir)
                        queue.put((t + length, next_state))
    cache[(room, side, level)] = paths
    return paths


def part_a(input, levels=9):
    # one recursive deployment plus eight recursive expansions
    cache = {}
    grids = {}
    generator = input_generator(input)
    while 1:
        line = next(generator)
        room = line[6]
        _ = next(generator)
        grid_recurse = Grid2d()
        width, height = grid_recurse.read_from_file_strings_generator(generator)
        grid_base = Grid2d()
        width, height = grid_base.read_from_file_strings_generator(generator)

        grids[room] = [grid_base, grid_recurse]
        try:
            _ = next(generator)
        except StopIteration:
            break

    midpoint = (width - 1) // 2

    # paths = compute_paths(grids, cache,'T', '>', 0, width)
    # print(paths)
    # return 0
    paths = compute_paths(grids, cache, "T", ">", levels, width)
    min_time = None
    for p, time in paths.items():
        if p[1] == ">":
            if min_time == None or time < min_time:
                min_time = time

    return min_time - 1


def part_b(input):
    assert 0, "not implemented"


if __name__ == "__main__":
    Run_2026_12().run_cmdline()
