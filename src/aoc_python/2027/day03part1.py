from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2027, "day03")

rows = len(data)
cols = len(data[0])

max_square_size = min(rows, cols)

count = 0

for square_size in range(1, max_square_size):
    for x in range(0, cols - square_size):
        for y in range(0, rows - square_size):
            a = data[y][x]
            b = data[y + square_size][x]
            c = data[y][x + square_size]
            d = data[y + square_size][x + square_size]

            if '.' not in (a,b,c,d):
                count += 1

print(count)