from utils.day_base import DayBase
from utils.data_input import input_generator


class Run_2026_02(DayBase):
    YEAR = "2026"
    DAY = "02"


def part_a(input):
    generator = input_generator(input)
    string = "roygbv"
    lookup = {string[i]: i for i in range(len(string))}

    pos = 0
    count = 0

    line = next(generator)

    for c in line:
        newpos = lookup[c]
        if newpos <= pos:
            count += 6
        count += newpos - pos
        pos = newpos
    return count


def part_b(input):
    generator = input_generator(input)
    string = "roygbv"
    lookup = {string[i]: i for i in range(len(string))}
    counts = {string[i]: 0 for i in range(len(string))}

    line = next(generator)
    for c in line:
        counts[c] += 1

    count = 0
    pos = 0
    process_order = "rvbgyo"
    for p in process_order:
        if counts[p] > 0:
            newpos = lookup[p]
            if newpos <= pos:
                count += 6
            count += newpos - pos
            count += (counts[p] - 1) * 6
            pos = newpos
    return count


if __name__ == "__main__":
    Run_2026_02().run_cmdline()
