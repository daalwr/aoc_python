from aoc_python.common.file_ops import load_lines, load_chars
from functools import reduce

data = load_lines(2027, "day01")

boxCounts = {}

for line in data:
    number = int(line)
    if number in boxCounts:
        boxCounts[number] += 1
    else:
        boxCounts[number] = 1

pairs = [(k, v) for k, v in boxCounts.items()]
sorted_keys = sorted(pairs, key=lambda x: x[1], reverse=True)
first3 = sorted_keys[:3]
product = reduce(lambda a, b: a * b, [x[0] for x in first3], 1)

print(product)