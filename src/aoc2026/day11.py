from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.range_set import RangeSet


class Run_2026_11(DayBase):
    YEAR = "2026"
    DAY = "11"


# Part b works but is very slow. First thing to try is to
# optimise the RangeSet class - we end up with about 80000
# ranges. May be better options beyond that.


def part_a(input):
    acc = 2026
    for line in input_generator(input):
        print(acc, line)
        fields = line.split()
        if len(fields) > 5:
            threshold = int(fields[8])
            op = fields[7]
            if op == "<" and not acc < threshold:
                continue
            if op == ">" and not acc > threshold:
                continue
        op = fields[3]
        if op == "+":
            val = int(fields[4])
            acc += val
        else:
            val = int(fields[2])
            acc = val - acc
        print("acc to ", acc)
    return acc


def get_prev(ranges, line):
    fields = line.split()
    if len(fields) > 5:
        threshold = int(fields[8])
        if_op = fields[7]
    else:
        if_op = None
    op = fields[3]
    if op == "+":
        n = int(fields[4])

    else:
        n = int(fields[2])

    new_ranges = RangeSet()

    for r_min, r_max in ranges.ranges:
        # print("looking at",r_min,r_max)
        if op == "+":
            prev_min = r_min - n
            prev_max = r_max - n
        else:
            prev_min = n - r_max + 1
            prev_max = n - r_min + 1

        if not if_op:
            # print("case 0")
            new_ranges.append((prev_min, prev_max))

        # try for prev_val meeting threshold
        if if_op == "<" and prev_min < threshold:
            # print("case 1")
            new_ranges.append((prev_min, min(prev_max, threshold)))
        elif if_op == ">" and prev_max > threshold + 1:
            # print("case 2")
            new_ranges.append((max(prev_min, threshold + 1), prev_max))
        # Or a NOP from val not meeting threshold
        if if_op == "<" and r_max >= threshold + 1:
            # print("case 3")
            new_ranges.append((max(r_min, threshold), r_max))
        elif if_op == ">" and r_min <= threshold:
            # print("case 4")
            new_ranges.append((r_min, min(threshold + 1, r_max)))

    return new_ranges


def part_b(input):
    ranges = RangeSet()
    ranges.append((2026, 2027))
    for line in reversed(list(input_generator(input))):
        print("-----")
        print(line)
        ranges = get_prev(ranges, line)
        print(len(ranges.ranges), ranges.count())
    return ranges.count()


if __name__ == "__main__":
    Run_2026_11().run_cmdline()
