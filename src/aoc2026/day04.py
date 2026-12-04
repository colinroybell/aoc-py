from utils.day_base import DayBase
from utils.data_input import input_generator
from utils.maths import lcm, gcd


class Run_2026_04(DayBase):
    YEAR = "2026"
    DAY = "04"

def barcode_insts(line):
    inst_forced = []
    count = 0
    ok = False
    while not ok:
        ok = True
        count += 1
        inst_forced.append(line[count-1])
        inst = inst_forced.copy()
        for i in range(count,len(line)):
            ref = i % count
            if line[i] != '?' and line[i] != inst[ref]:
                if inst[ref] == '?':
                    inst[ref]= line[i]
                else:
                    ok = False    
                    break
    return count            




def part_a(input):
    generator = input_generator(input)
    total = 0
    for line in generator:
        print(line,barcode_insts(line))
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
