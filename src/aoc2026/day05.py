from utils.day_base import DayBase
from utils.data_input import input_generator
import re


class Run_2026_05(DayBase):
    YEAR = "2026"
    DAY = "05"


def construct_button(button):
    # [A]
    m = re.match(r"\[(\d)\]", button)
    if m:

        def fn(input, source):
            return (input * 10 + int(m.group(1)), source + button)

        return fn
    # [*A]
    m = re.match(r"\[\*(\d)\]", button)
    if m:

        def fn(input, source):
            return (input * int(m.group(1)), source + button)

        return fn
    # [/A]
    m = re.match(r"\[\/(\d)\]", button)
    if m:

        def fn(input, source):
            return (input // int(m.group(1)), source + button)

        return fn
    # [A->B]
    m = re.match(r"\[(\d)->(\d)\]", button)
    if m:

        def fn(input, source):
            return (int(str(input).replace(m.group(1), m.group(2))), source + button)

        return fn
    # [oct]
    if button == "[oct]":

        def fn(input, source):
            return (int(oct(input)[2:]), source + button)

        return fn
    if button == "[bksp]":

        def fn(input, source):
            return (input // 10, source + button)

        return fn
    assert 0, button + " not found"


def part_a(input, part="a"):
    generator = input_generator(input)
    line = next(generator)
    buttons = [construct_button(t) for t in line.split(" ")]
    found = set()
    cands = [(0, "")]
    found.add(0)
    round = 0
    while len(cands) and (round < 3 or part == "b"):
        round += 1
        new_cands = []
        for n, source in cands:
            for b in buttons:
                (val, new_source) = b(n, source)
                if val not in found:
                    if part == "a" or val <= 9999:
                        new_cands.append((val, new_source))
                        found.add(val)
        cands = new_cands
    return sum([n for n in found])


def part_b(input):
    return part_a(input, part="b")


if __name__ == "__main__":
    Run_2026_05().run_cmdline()
