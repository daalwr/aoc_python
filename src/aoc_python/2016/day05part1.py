from aoc_python.common.file_ops import load_lines
import hashlib

input = load_lines(2016, "day05test")[0]

code = ""
index = 0

while(len(code) < 8):
    hash_input = f"{input}{index}"
    res = hashlib.md5(hash_input.encode("utf-8"))
    hex_digest = res.hexdigest()
    if(hex_digest.startswith("00000")):
        code += hex_digest[5]
    index += 1

print(code)