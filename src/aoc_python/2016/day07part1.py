from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2016, "day07")

def is_substring_abba(input: str) -> str:
    return input[0] == input[3] and input[1] == input[2] and input[0] != input[1]

count = 0

for row in data:
    index = 0
    abba_found_outside = False
    abba_found_inside = False
    inside_square_brackets = False

    while index <= len(row) - 4:
        substring = row[index:index+4]

        if "[" in substring:
            inside_square_brackets = True
        elif "]" in substring:
            inside_square_brackets = False
        elif is_substring_abba(substring):
            if(inside_square_brackets):
                abba_found_inside = True
            else:
                abba_found_outside = True
        index += 1


    does_ip_support_tls = abba_found_outside and not abba_found_inside

    if does_ip_support_tls:
        count += 1


print(count)