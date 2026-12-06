from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d


class Run_2026_06(DayBase):
    YEAR = "2026"
    DAY = "06"


def construct_side(grid, connections, dir, base, first):
    count = 1
    node = first
    prev = base
    while 1:
        grid.set(count * dir, node)
        if len(connections[node]) == 2:
            # found other corner
            return count
        for other in connections[node]:
            if other != prev and len(connections[other]) < 4:
                next = other
                break
        else:
            assert 0
        prev = node
        node = next
        count += 1


def find_interior_point(grid, connections, x, y):
    list_1 = connections[grid.get(Vec2d(x - 1, y))]
    list_2 = connections[grid.get(Vec2d(x, y - 1))]
    point_set = set(list_1) & set(list_2)
    # remove known intersection
    point_set.remove(grid.get(Vec2d(x - 1, y - 1)))
    assert len(point_set) == 1
    point = point_set.pop()
    grid.set(Vec2d(x, y), point)
    return point


def part_a(input, part="a", target_id=None, target_coords=None):
    generator = input_generator(input)
    grid = Grid2d()
    connections = {}
    for line in generator:
        (a, b) = line.split("-")
        a = int(a)
        c = [int(n) for n in b.split(",")]
        for id in c:
            if a not in connections:
                connections[a] = []
            if id not in connections:
                connections[id] = []
            connections[a].append(id)
            connections[id].append(a)

    # Find a corner
    for a, c in connections.items():
        if len(c) == 2:
            grid.set(Vec2d(0, 0), a)
            width = construct_side(grid, connections, Vec2d(1, 0), a, c[0])
            height = construct_side(grid, connections, Vec2d(0, 1), a, c[1])
            assert width == height
            size = width
            assert size % 2 == 0
            break

    # Fill in grid
    if part == "a":
        for y in range(1, size // 2 + 1):
            for x in range(1, size // 2 + 1):
                point = find_interior_point(grid, connections, x, y)

        return point
    else:
        poi = [1, 2, 3, target_id]
        locations = {}
        for y in range(1, size + 1):
            for x in range(1, size + 1):
                point = find_interior_point(grid, connections, x, y)

        for y in range(0, size + 1):
            for x in range(0, size + 1):
                loc = Vec2d(x, y)
                point = grid.get(loc)
                if point in poi:
                    locations[point] = loc

        diff21 = locations[2] - locations[1]
        diff31 = locations[3] - locations[1]
        diff_target_1 = locations[target_id] - locations[1]

        # Do by a search over the eight possible matrices rather than trying to solve directly

        for mul0 in range(-1, 2, 2):
            for mul1 in range(-1, 2, 2):
                for flip in range(2):
                    if flip == 0:
                        m00 = mul0
                        m01 = 0
                        m10 = 0
                        m11 = mul1
                    else:
                        m00 = 0
                        m01 = mul0
                        m10 = mul1
                        m11 = 0

                    def mapping(v, m00, m01, m10, m11):
                        return Vec2d(v.x * m00 + v.y * m01, v.x * m10 + v.y * m11)

                    if (
                        target_coords[1] + mapping(diff21, m00, m01, m10, m11)
                        == target_coords[2]
                        and target_coords[1] + mapping(diff31, m00, m01, m10, m11)
                        == target_coords[3]
                    ):
                        return target_coords[1] + mapping(
                            diff_target_1, m00, m01, m10, m11
                        )


def part_b(
    input,
    target_id=2026,
    target_coords=[[], Vec2d(47, 30), Vec2d(29, 59), Vec2d(56, 35)],
):
    return part_a(input, part="b", target_id=target_id, target_coords=target_coords)


if __name__ == "__main__":
    Run_2026_06().run_cmdline()
