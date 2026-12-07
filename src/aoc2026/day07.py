from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.vec_2d import Vec2d
from random import randint


class Run_2026_07(DayBase):
    YEAR = "2026"
    DAY = "07"


def sign(n):
    if n > 0:
        return n / 2
    if n > 0:
        return 1
    elif n == 0:
        return 0
    elif n == -1:
        return -1
    else:
        return -(-n) // 2


class Point:
    def __init__(self, name, string, points):
        self.name = name
        self.loc = None
        self.string = string
        self.points = points
        points[name] = self

    def get_location(self, part="a"):
        if self.loc and part == "a":
            return self.loc
        string = self.string
        points = self.points

        if string[0] == "at":
            coords = [int(n) for n in string[1].split(",")]
            self.loc = Vec2d(coords[0], coords[1])
        elif string[1] == "from":
            coords = [int(n) for n in string[0].split(",")]
            diff = Vec2d(coords[0], coords[1])
            if string[2] in points and points[string[2]].get_location():
                self.loc = points[string[2]].get_location() + diff
        else:
            if (
                string[1] in points
                and points[string[1]].get_location()
                and string[3] in points
                and points[string[3]].get_location()
            ):
                self.loc = (
                    points[string[1]].get_location() + points[string[3]].get_location()
                ) // 2
        print(self.name, self.loc)
        return self.loc


def part_a(input):
    points = {}
    for line in input_generator(input):
        fields = line.split(" ")
        point = Point(fields[0], fields[2:], points)

    return points["SHOVEL"].get_location()


# This eventually converges to the answer but is incredibly slow. Would need to do
# something with a simplified set of equations (we know a group of points which are fixed and others at a known distance from each other)


def part_b(input, target="X"):
    rules = []
    points = {}
    for line in input_generator(input):
        fields = line.split(" ")
        rules.append(fields)
        if fields[0] not in points:
            point = Point(fields[0], None, points)
        if fields[2] == "at":
            coords = [int(n) for n in fields[3].split(",")]
            fields[3] = Vec2d(coords[0], coords[1])
        elif fields[3] == "from":
            if fields[4] not in points:
                point = Point(fields[4], None, points)
            coords = [int(n) for n in fields[2].split(",")]
            fields[2] = Vec2d(coords[0], coords[1])
        elif fields[2] == "between":
            if fields[3] not in points:
                point = Point(fields[3], None, points)
            if fields[5] not in points:
                point = Point(fields[5], None, points)
    for p in points.values():
        p.loc = Vec2d(0, 0)

    change = True
    while change:
        change = False
        for rule in rules:
            if isinstance(rule[2], str) and rule[2] == "at":
                if points[rule[0]].loc != rule[3]:
                    points[rule[0]].loc = rule[3]
                    # print(rule[0],rule[3])
                    change = True
            elif rule[3] == "from":
                diff = points[rule[4]].loc + rule[2] - points[rule[0]].loc

                points[rule[0]].loc += diff / 2
                points[rule[4]].loc -= diff / 2

                if rule[0] == "X":
                    print(rule, points[rule[0]].loc, points[rule[4]].loc)
            else:
                diff = (
                    points[rule[3]].loc / 2
                    + points[rule[5]].loc / 2
                    - points[rule[0]].loc
                )
                points[rule[0]].loc += diff / 3
                points[rule[3]].loc -= diff / 3
                points[rule[5]].loc -= diff / 3

    return points["X"].loc


if __name__ == "__main__":
    Run_2026_07().run_cmdline()
