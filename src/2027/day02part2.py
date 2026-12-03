from file_ops import load_chars

instructions = load_chars("day02.txt")

instructionsWithCount = {}

for i in instructions:
    if i in instructionsWithCount:
        instructionsWithCount[i] += 1
    else:
        instructionsWithCount[i] = 1

sequence = ('r', 'o', 'y', 'g', 'b', 'v')
index = 0

for n in range(len(instructions)):
    bestMove = None
    bestSteps = 0
    for possMove in [x for x in instructionsWithCount.items() if x[1] > 0]:
        steps = 0
        while(steps == 0 or sequence[(index + steps) % 6] != possMove[0]):
            steps += 1
        if(steps > bestSteps):
            bestMove = possMove[0]
            bestSteps = steps
    instructionsWithCount[bestMove] -= 1
    index += bestSteps

print(index)