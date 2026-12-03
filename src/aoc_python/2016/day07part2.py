from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2016, "day07")

def is_substring_aba(input: str) -> str:
    return input[0] == input[2] and input[0] != input[1]


def calculate_inverse_aba(input: str) -> str:
    return f"{input[1]}{input[0]}{input[1]}"

count = 0

for row in data:
    index = 0
    abas_found_inside = set()
    abas_found_outside = set()
    inside_square_brackets = False

    while index <= len(row) - 3:
        substring = row[index:index+3]

        if "[" in substring:
            inside_square_brackets = True
        elif "]" in substring:
            inside_square_brackets = False
        elif is_substring_aba(substring):
            if(inside_square_brackets):
                abas_found_inside.add(substring)
            else:
                abas_found_outside.add(substring)
        index += 1

    match_found = False

    for candidate in abas_found_inside:
        if calculate_inverse_aba(candidate) in abas_found_outside:
            match_found = True
            break

    if match_found:
        count += 1

print(count)