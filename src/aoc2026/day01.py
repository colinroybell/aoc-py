from utils.day_base import DayBase
from utils.data_input import input_generator


class Run_2026_01(DayBase):
    YEAR = "2026"
    DAY = "01"


def part_a(input, part="a"):
    generator = input_generator(input)
    counts = {}
    for line in generator:
        val = int(line)
        if val not in counts:
            counts[val] = 1
        else:
            counts[val] += 1

    score = 1
    for round in range(3):
        optimum = None
        best_v = 0
        for v, count in counts.items():
            if (
                optimum == None
                or (part == "a" and count > optimum)
                or (part == "b" and count < optimum)
            ):
                optimum = count
                best_v = v
        del counts[best_v]
        score *= best_v
    return score


def part_b(input):
    return part_a(input, part="b")


if __name__ == "__main__":
    Run_2026_01().run_cmdline()
