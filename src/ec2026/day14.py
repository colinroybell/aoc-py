from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d
from queue import PriorityQueue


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


def get_parent(c, parents):
    while parents[c] != None:
        c = parents[c]
    return c


def set_frame(c):
    if c == None:
        return "frame"
    else:
        return c


def add_edge(edges, a, b, part):
    """if part 2 we want to add one-way edges. If part 3 we want both-way so we can loop round for the spells"""
    if a not in edges:
        edges[a] = {}
    if b not in edges:
        edges[b] = {}
    if part == 2:
        if b in edges[a]:
            edges[a][b] += 1
        elif a in edges[b]:
            edges[b][a] += 1
        else:
            edges[a][b] = 1
    else:
        if b in edges[a]:
            edges[a][b] += 1
        else:
            edges[a][b] = 1
        if a in edges[b]:
            edges[b][a] += 1
        else:
            edges[b][a] = 1


def score(edges, spells):
    parents = {}
    queue = PriorityQueue()
    for c in edges:
        parents[c] = None
        for c_n in edges[c]:
            queue.put((edges[c][c_n], (c, c_n)))

    for s in spells:
        p_s = get_parent(s, parents)
        for e in edges[s]:
            p_e = get_parent(e, parents)
            if p_s != p_e:
                parents[p_e] = p_s

    total = 0
    while not queue.empty():
        x = queue.get()
        (count, y) = x
        (a, b) = y
        p_a = get_parent(a, parents)
        p_b = get_parent(b, parents)
        if p_a == p_b:
            continue
        total += count
        parents[p_a] = p_b
    return total


def part_2(input, part=2):
    grid = Grid2d()
    (width, height) = grid.read_from_file_strings(input)
    count = 0
    edges = {}
    for x in range(-1, width):
        for y in range(-1, height):
            c = set_frame(grid.get(Vec2d(x, y)))
            c_h = set_frame(grid.get(Vec2d(x + 1, y)))
            c_v = set_frame(grid.get(Vec2d(x, y + 1)))
            add_edge(edges, c, c_h, part)
            add_edge(edges, c, c_v, part)
    if part == 2:
        return score(edges, [])
    else:
        edge_list = list(edges.keys())
        edge_list.remove("frame")
        best_score = None
        for a in range(len(edge_list)):
            for b in range(a + 1, len(edge_list)):
                s = score(edges, [edge_list[a], edge_list[b]])
                if best_score == None:
                    best_score = s
                else:
                    best_score = min(best_score, s)
        return best_score


def part_3(input):
    return part_2(input, part=3)


if __name__ == "__main__":
    Run_2026_14().run_cmdline()
