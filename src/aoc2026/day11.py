from utils.day_base import DayBase
from utils.data_input import input_generator


class Run_2026_11(DayBase):
    YEAR = "2026"
    DAY = "11"


def part_a(input):
    acc = 2026
    for line in input_generator(input):
        print(acc, line)
        fields = line.split()
        if len(fields) > 5:
            threshold = int(fields[8])
            op = fields[7]
            if op == '<' and not acc < threshold:
                continue
            if op == '>' and not acc > threshold:
                continue
        op = fields[3]
        if op == '+':
            val = int(fields[4])
            acc += val
        else:
            val = int(fields[2])
            acc = val - acc
        print('acc to ', acc) 
    return acc

def get_prev(val, line):
    fields = line.split()
    if len(fields) > 5:
        threshold = int(fields[8])
        if_op = fields[7]
    else:
        if_op = None    
    op = fields[3]
    if op == '+':
        n = int(fields[4])
        prev_val = val - n
    else:
        n = int(fields[2])
        prev_val = n - val

    res = []
    if not if_op:
        res.append(prev_val)
    # try for prev_val meeting threshold
    if if_op == '<' and prev_val < threshold:
        res.append(prev_val)
    elif if_op == '>' and prev_val > threshold:    
        res.append(prev_val)
    # Or a NOP from val not meeting threshold
    if if_op == '<' and val >= threshold:
        res.append(val)
    elif if_op == '>' and val <= threshold:
        res.append(val)        

    return res

# Next to try: doing it in ranges as this seems to work for the first part of b

def part_b(input):
    vals = set([2026])
    for line in reversed(list(input_generator(input))):
        print(line, len(vals), vals)
        new_vals = set()
        for v in vals:
            res = get_prev(v,line)
            for r in res:
                new_vals.add(r)
        vals = new_vals
        if len(vals) > 1000: 
            break
    return len(vals)            




if __name__ == "__main__":
    Run_2026_11().run_cmdline()
