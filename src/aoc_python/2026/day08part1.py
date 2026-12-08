from aoc_python.common.file_ops import load_lines

data = load_lines(2026, "day08")

seed = data[0].split(": ")[1]
start = int(data[1].split(": ")[1])
length = int(data[2].split(": ")[1])

foo = seed
i = 0
while len(foo) < start + length:
    substring = foo[i:i+i+1]
    foo = foo + substring[::-1]
    i += 1

print(foo[start-1:start+length-1])