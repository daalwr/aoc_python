from aoc_python.common.file_ops import load_lines, load_chars

input = "".join(load_lines(2027, "day04"))

input_length = len(input)
result_found = False
index = 1

while not result_found and index < input_length: 
    substring = input[0:index]

    observations = [""] * index
    contradiction_found = False

    for i in range(0, input_length // index ):
        foo = input[index * i : index * i + index]
        for j in range(0, len(foo)):
            value = foo[j]
            if value != "?" and observations[j] != "" and observations[j] != value:
                contradiction_found = True
            elif value != "?":
                observations[j] = value

    index += 1
    if contradiction_found == False :
        result_found = True
        print(len(observations))