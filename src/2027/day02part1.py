from file_ops import load_chars

instructions = load_chars("day02.txt")

sequence = ('r', 'o', 'y', 'g', 'b', 'v')

index = 0

for i in instructions:
    steps = 0
    while(steps == 0 or sequence[index % 6] != i):
        index = index + 1
        steps = steps + 1

print(index)