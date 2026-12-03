from aoc_python.common.file_ops import load_lines
import hashlib

input = load_lines(2016, "day05test")[0]

code = [" "] * 8
index = 0
chars_found = 0

while(chars_found < 8):
    hash_input = f"{input}{index}"
    res = hashlib.md5(hash_input.encode("utf-8"))
    hex_digest = res.hexdigest()
    if(hex_digest.startswith("00000")):
        position_char = int(hex_digest[5], 16)
        if(position_char < 8 and code[position_char] == " "):
            code[position_char] = hex_digest[6]
            chars_found += 1
    index += 1

print("".join(code))