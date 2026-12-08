from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2016, "day08")

screen = []


width = 50
height = 6

for i in range(0, 6):
    screen.append("." * 50)

for row in data:
    if "rect" in row:
        a,b = row.split(" ")[1].split("x")
        for r in range(0, int(b)):
            screen[r] = ("#" * int(a)) + screen[r][int(a):]
    if "rotate column" in row:
        x,n = row.split("=")[1].split(" by ")
        for i in range(0, int(n)):
            new_screen = []
            new_screen.append(screen[0][:int(x)] + screen[-1][int(x)] + screen[0][int(x)+1:])
            for i in range(1, int(height)):
                new_screen.append(screen[i][:int(x)] + screen[i-1][int(x)] + screen[i][int(x)+1:])
            screen = new_screen
    if "rotate row" in row:
        y,n = row.split("=")[1].split(" by ")
        for i in range (0, int(n)):
            screen[int(y)] = screen[int(y)][-1] + screen[int(y)][0:-1]


count = 0

for r in screen:
    for c in r:
        if c == "#":
            count += 1

print(count)


