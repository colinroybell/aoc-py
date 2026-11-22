from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.maths import lcm

# TODO: tidy up code - algorithm is fine


class Run_2026_13(DayBase):
    YEAR = "2026"
    DAY = "13"
    PREFIX = "ec"


class Hand:
    def __init__(self, hands, direction, current, move):
        self.hands = hands
        self.direction = direction
        self.current = current
        self.move = move


def hits_computation(h1_start, h1_movement, h2_start, h2_movement, div):

    h2_start -= h1_start
    h2_movement -= h1_movement

    if h2_movement < 0:
        h2_movement *= -1
        h2_start *= -1

    hits = (h2_start + h2_movement) // div - h2_start // div

    return hits


def hand_overlaps(h1, h2):
    div = lcm(h1.hands, h2.hands)
    mid_time = min(h1.move, h2.move)

    h1_mul = div // h1.hands
    h1_start = h1.current * h1_mul
    h1_movement = mid_time * h1.direction * h1_mul
    h1_mid_start = h1_start + h1_movement

    h1_second_movement = (h1.move - mid_time) * h1.direction * h1_mul

    h2_mul = div // h2.hands
    h2_start = h2.current * h2_mul
    h2_movement = mid_time * h2.direction * h2_mul
    h2_mid_start = h2_start + h2_movement

    h2_second_movement = (h2.move - mid_time) * h2.direction * h2_mul

    hits1 = hits_computation(h1_start, h1_movement, h2_start, h2_movement, div)
    hits2 = hits_computation(
        h1_mid_start, h1_second_movement, h2_mid_start, h2_second_movement, div
    )

    print(
        "h1",
        h1_start,
        h1_movement,
        "h2",
        h2_start,
        h2_movement,
        "div",
        div,
        "hits",
        hits1,
    )
    print(
        "2- h1",
        h1_mid_start,
        h1_second_movement,
        "h2",
        h2_mid_start,
        h2_second_movement,
        "div",
        div,
        "hits",
        hits2,
    )

    return hits1 + hits2


def part_1(input, calib=False):
    hand_count = 3

    generator = input_generator(input)
    dir_lookup = {"CW": 1, "CCW": -1}
    hands = [Hand(0, 0, 0, 0) for _ in range(hand_count)]
    count = 0
    total = 0
    if calib:
        expected_total = 0
    for line in generator:
        if not line:
            continue
        count += 1
        if calib and count == 1:
            clock = line
            if clock.startswith("TOTAL"):
                return total
            line = next(generator)

        field_name, values = line.split(" ")
        h_val_strings = values.split(":")
        if field_name == "direction":
            h_val = [dir_lookup[s] for s in h_val_strings]
        else:
            h_val = [int(s) for s in h_val_strings]

        for i in range(hand_count):
            print(field_name, h_val[i])
            setattr(hands[i], field_name, h_val[i])
        if count == 4:
            if calib:
                line = next(generator)
                expected_total += int(line.split(" ")[1])
            for i in range(hand_count):
                for j in range(i + 1, hand_count):
                    total += hand_overlaps(hands[i], hands[j])
            if calib:
                print(total, expected_total)
                assert total == expected_total
                if total != expected_total:
                    print(clock, "FAIL")
                    total = expected_total
            count = 0
    return total


def part_2(input, calib=False):
    return part_1(input, calib)


def part_3(input, calib=False):
    return part_1(input, calib)


if __name__ == "__main__":
    Run_2026_13().run_cmdline()
