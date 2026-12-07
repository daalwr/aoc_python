from aoc_python.common.file_ops import load_lines, load_chars
from itertools import product
import re

input = load_lines(2027, "day05")[0]

class Operation:
    def __init__(self):
        pass

operations = []

class Append(Operation):

    def __init__(self, value):
        self.value = value

    def execute(self, input: str):
        if input == "0":
            return self.value
        else:
            return input + self.value


append_operations_regex = r"\[(\d)\]"
append_matches = re.findall(append_operations_regex, input)

# print(Append("5").execute("9"))
# print(Append("5").execute("0"))

for m in append_matches:
    operations.append(Append(m))

class Multiply(Operation):

    def __init__(self, value):
        self.value = int(value)

    def execute(self, input: str):
        return str(int(input) * self.value)

multiply_operations_regex = r"\[\*(\d)\]"
multiply_matches = re.findall(multiply_operations_regex, input)

# print(Multiply("5").execute("9"))
# print(Multiply("5").execute("0"))

for m in multiply_matches:
    operations.append(Multiply(m))

class Divide(Operation):

    def __init__(self, value):
        self.value = int(value)

    def execute(self, input: str):
        return str(int(input) // self.value)

divide_operations_regex = r"\[/(\d)\]"
divide_matches = re.findall(divide_operations_regex, input)

# print(Divide("5").execute("11"))
# print(Divide("5").execute("0"))

for m in divide_matches:
    operations.append(Divide(m))

class Replace(Operation):

    def __init__(self, old, new):
        self.old = old
        self.new = new

    def execute(self, input: str):
        return input.replace(self.old, self.new)

replace_operations_regex = r"\[(\d\->\d)\]"
replace_matches = re.findall(replace_operations_regex, input)

# print(Replace("1","2").execute("1234"))

for m in replace_matches:
    operations.append(Replace(m[0], m[3]))

class Oct(Operation):
    def execute(self, input: str) -> str:
        return str(oct(int(input)))[2:]

oct_operations_regex = r"\[oct\]"
oct_matches = re.search(oct_operations_regex, input)

if(oct_matches != None):
    operations.append(Oct())

# print(Oct().execute(123))

class Bksp(Operation):
    def execute(self, input: str) -> str:
        if(len(input) == 1):
            return "0"
        else:
            return input[0:-1]

# print(Bksp().execute("123"))
# print(Bksp().execute("1"))
# print(Bksp().execute("0"))
    
bksp_operations_regex = r"\[bksp\]"
bksp_matches = re.search(bksp_operations_regex, input)

if(bksp_matches != None):
    operations.append(Bksp())

possible_results = set()

for instructions in list(product(operations, repeat=3)):
    value = "0"
    for i in instructions:
        value = i.execute(value)
    possible_results.add(int(value))

print(sorted(possible_results))
print(sum(possible_results))