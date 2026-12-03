from aoc_python.common.file_ops import load_lines, load_chars
import re

lines = load_lines(2016, "day03")

count = 0

for line in lines:
    list = re.findall("\\d+", line)
    numbers = [int(x) for x in list]
    sorted_numbers = sorted(numbers)
    if(sorted_numbers[0] + sorted_numbers[1] > sorted_numbers[2]):
        count += 1

print(count)