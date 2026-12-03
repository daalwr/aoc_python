from aoc_python.common.file_ops import load_lines, load_chars
import re
import operator 

data = load_lines(2016, "day04")
valid_sector_ids = 0

def calculate_checksum(input: str) -> str:
    room_code = input.split("[")
    letters = re.findall("[a-z]", room_code[0])
    letter_counts = {}
    for l in letters:
        if l in letter_counts:
            letter_counts[l] -= 1
        else:
            letter_counts[l] = -1
    sorted_letter_counts = sorted(letter_counts.items(), key = operator.itemgetter(1, 0))
    checksum_chars = [x[0] for x in sorted_letter_counts]
    checksum_string = "".join(checksum_chars)
    return checksum_string[:5]

def extract_checksum(input: str) -> str:
    result = re.search("\\[([a-z]+)\\]", input)
    return result.group(1)

def extract_sector_id(input: str) -> str:
    result = re.search("\\d+", input).group(0)
    return int(result)

for row in data:
    calculated_checksum = calculate_checksum(row)
    reference_checksum = extract_checksum(row)

    if(calculated_checksum == reference_checksum):
        sector_id = extract_sector_id(row)
        valid_sector_ids += sector_id

print(valid_sector_ids)