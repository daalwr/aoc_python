from aoc_python.common.file_ops import load_lines, load_chars

instructions = load_chars(2027, "day02")

sequence = list("roybgv")
index = 0

for i in instructions:
    steps = 0
    while(steps == 0 or sequence[index % 6] != i):
        index = index + 1
        steps = steps + 1

print(index)