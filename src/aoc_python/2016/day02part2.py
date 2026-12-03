from aoc_python.common.file_ops import load_lines, load_chars

instructions = load_lines(2016, "day02")

x, y = (0,2)

keypad = """    1
  2 3 4
5 6 7 8 9
  A B C
    D"""

def lookup_location(x, y):
    return keypad.splitlines()[y][x*2]

def is_valid(x,y):
    try:
        new_location = lookup_location(x,y)
        return new_location != " " and x >= 0 and y >= 0
    except:
        return False

answer = ""

for row in instructions:
    for move in row:
        if(move == "U"):
            if is_valid(x, y - 1):
                y -= 1
        if(move == "R"):
            if is_valid(x + 1, y):
                x += 1
        if(move == "D"):
            if is_valid(x, y + 1):
                y += 1
        if(move == "L"):
            if is_valid(x - 1, y):
                x -= 1
    answer += str(lookup_location(x,y))

print(answer)