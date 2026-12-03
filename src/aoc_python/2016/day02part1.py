from aoc_python.common.file_ops import load_lines, load_chars

instructions = load_lines(2016, "day02")

x, y = (1,1)

def lookup_location(x, y):
    return 1 + x + 3 * y

answer = ""

for row in instructions:
    for move in row:
        if(move == "U"):
            y = max(0, y - 1)
        if(move == "R"):
            x = min(2, x + 1)
        if(move == "D"):
            y = min(2, y + 1)
        if(move == "L"):
            x = max(0, x - 1)
    answer += str(lookup_location(x,y))

print(answer)