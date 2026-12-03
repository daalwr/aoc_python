from aoc_python.common.file_ops import load_lines, load_chars
import re

lines = load_lines(2016, "day03")

count = 0

strings = [re.findall("\\d+", line) for line in lines]

numbers = [[int(x) for x in row] for row in strings]

total_loops = int(len(lines) / 3)

for r in range(0, total_loops):
    for c in range(0, 3):
        x = numbers[r * 3][c]
        y = numbers[r * 3 + 1][c]
        z = numbers[r * 3 + 2][c]
        sorted_numbers = sorted([x,y,z])
        if(sorted_numbers[0] + sorted_numbers[1] > sorted_numbers[2]):
            count += 1

print(count)