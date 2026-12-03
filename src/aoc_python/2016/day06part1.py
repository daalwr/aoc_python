from aoc_python.common.file_ops import load_lines

data = load_lines(2016, "day06")

message_length = len(data[0])

counts = [{} for _ in range(message_length)]

for row in data:
    for i in range(0, message_length):
        counter_dict = counts[i]
        character = row[i]
        if character in counter_dict:
            counter_dict[character] += 1
        else:
            counter_dict[character] = 1

answer = ""

for count_obj in counts:
    list = sorted(count_obj.items(), key=lambda x: x[1], reverse=True)
    answer += list[0][0]

print(answer)