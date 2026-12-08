from aoc_python.common.file_ops import load_lines
from math import isqrt

data = load_lines(2026, "day08")

seed = data[0].split(": ")[1]
start = int(data[1].split(": ")[1]) + 100000000000000
length = int(data[2].split(": ")[1])

def upper_triangular(x):
    return (isqrt(8 * x + 1) - 1) // 2 + 1

def lookup_value(index: int) -> str:
    if(index < len(seed)):
        return seed[index]
    else:
        # print(f"Looking up index {index} in the full sequence")

        index_in_tn_sequence = index - len(seed)
        # print(f"This is the index {index_in_tn_sequence} value in the non-seed sequence")

        triangular_number_index = upper_triangular(index_in_tn_sequence)
        # print(f"The triangular number (width of the copy window) has n value {triangular_number_index}")

        triangular_number = triangular_number_index * (triangular_number_index + 1) // 2
        # print(f"The triangular number has value {triangular_number}")

        window_start = len(seed) + triangular_number - triangular_number_index
        window_end = len(seed) + triangular_number - 1
        # print(f"So the window starts at {window_start} and ends at {window_end}")

        diff = index - window_start
        # print(f"We are {diff} characters into the window")

        matching_character_index = 2 * triangular_number_index - diff - 2
        # print(f"Matching character index: {matching_character_index}")

        return lookup_value(matching_character_index)

result = ""

i = 0
while i < length:
    result = result + lookup_value(i + start - 1)
    i += 1

print(result)