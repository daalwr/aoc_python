from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2016, "day01")[0].split(", ")


facing = 0

def calc_new_facing(current_facing: int, instruction: str) -> str:
    if(instruction[0] == "R"):
        return current_facing + 1
    else:
        return current_facing - 1

x, y  = (0,0)

for i in data:
    facing = calc_new_facing(facing, i) % 4
    steps = int(i[1:])
    if(facing == 0):
        y += steps
    if(facing == 1):
        x += steps
    if(facing == 2):
        y -= steps
    if(facing == 3):
        x -= steps

print(abs(x) + abs(y))