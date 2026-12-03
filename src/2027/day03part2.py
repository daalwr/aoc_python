from file_ops import load_lines

data = load_lines("day03.txt")

rows = len(data)
cols = len(data[0])

max_square_size = min(rows, cols)

count = 0

for square_size in range(1, max_square_size):
    for x in range(0, cols - square_size):
        for y in range(0, rows - square_size):
            for z in range(0, square_size):
                a = data[y][x + z]
                b = data[y + square_size - z][x]
                c = data[y + z][x + square_size]
                d = data[y + square_size][x + square_size - z]
                if '.' not in (a,b,c,d):
                    count += 1

print(count)