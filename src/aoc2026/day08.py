from utils.day_base import DayBase
from utils.data_input import input_generator
from math import sqrt


class Run_2026_08(DayBase):
    YEAR = "2026"
    DAY = "08"


def prev_pos(n, length):
    if n < length:
        return n
    n -= length

    round = int(sqrt(n * 2))
    total = (round * (round + 1)) // 2
    if total <= n:
        round += 1
        total += round
    return round - 1 + total - n - 1


def get_char(pos, seed):
    pos -= 1
    length = len(seed)
    while pos >= length:
        pos = prev_pos(pos, length)
    return seed[pos]


def part_a(input, part="a"):
    generator = input_generator(input)
    seed = next(generator).split(" ")[-1]
    start = int(next(generator).split(" ")[-1])
    length = int(next(generator).split(" ")[-1])
    if part == "b":
        start += 100000000000000
    output = ""
    for pos in range(start, start + length):
        output += get_char(pos, seed)
    return output


def part_b(input):
    return part_a(input, part="b")


if __name__ == "__main__":
    Run_2026_08().run_cmdline()
