from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.maths import lcm, gcd


class Run_2026_04(DayBase):
    YEAR = "2026"
    DAY = "04"


# To think about: is there a more efficient way of solving this one?


def barcode_insts(line):
    avoid = [False for _ in range(len(line))]
    for i in range(len(line)):
        if line[i] == "?":
            continue
        for j in range(i + 1, len(line)):
            if line[j] == "?":
                continue
            if line[i] != line[j]:
                avoid[j - i] = True
    ok = False
    insts = 0
    while not ok:
        insts += 1
        ok = True
        for i in range(insts, len(line), insts):
            if avoid[i]:
                ok = False
                break
    return insts


def part_a(input):
    generator = input_generator(input)
    total = 0
    for line in generator:
        total += barcode_insts(line)
    return total


def part_b(input):
    generator = input_generator(input)
    barcode = ""
    for line in generator:
        barcode += line
    return barcode_insts(barcode)


if __name__ == "__main__":
    Run_2026_04().run_cmdline()
