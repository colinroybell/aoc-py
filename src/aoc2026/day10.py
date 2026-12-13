from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.grid_2d import Grid2d
from utils.vec_2d import Vec2d
from utils.maze import MazeStructure, MazeAdjacency, grid_to_maze


class Run_2026_10(DayBase):
    YEAR = "2026"
    DAY = "10"


def part_a(input):
    grid = Grid2d()
    generator = input_generator(input)
    prod = 1
    while 1:
        grid = Grid2d()
        (width, height) = grid.read_from_file_strings_generator(generator)
        if height == 0:
            break
        moves = 0
        print(width, height)
        for y in range(height):
            for x in range(width):
                pos = Vec2d(x, y)
                if grid.get(pos) == "@":
                    maze = grid_to_maze(grid, pos)
                    print("maze", pos)
                    print(grid.to_string_as_characters(width, height))
                    for id in maze.nodes.keys():
                        node = maze.nodes[id]
                        print(id, node.adjs)
                    id = 0
                    prev_id = None
                    path = 0
                    while 1:
                        node = maze.nodes[id]
                        if node.poi == "S":
                            break
                        for adj in node.adjs:
                            if adj.id != prev_id:
                                path += adj.dist
                                prev_id = id
                                id = adj.id
                                break
                    moves += path
        prod *= moves
    return prod


def part_b(input):
    assert 0, "not implemented"


if __name__ == "__main__":
    Run_2026_10().run_cmdline()
