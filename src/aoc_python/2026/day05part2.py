from aoc_python.common.file_ops import load_lines, load_chars
from itertools import product
import re

input = load_lines(2027, "day05test")[0]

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
            result = input + self.value
            if(int(result) >= 10000):
                return input
            else:
                return result

append_operations_regex = r"\[(\d)\]"
append_matches = re.findall(append_operations_regex, input)

for m in append_matches:
    operations.append(Append(m))

class Multiply(Operation):

    def __init__(self, value):
        self.value = int(value)

    def execute(self, input: str):
        result = int(input) * self.value
        if result >= 10000:
            return input
        else:
            return str(result)

multiply_operations_regex = r"\[\*(\d)\]"
multiply_matches = re.findall(multiply_operations_regex, input)

for m in multiply_matches:
    operations.append(Multiply(m))

class Divide(Operation):

    def __init__(self, value):
        self.value = int(value)

    def execute(self, input: str):
        return str(int(input) // self.value)

divide_operations_regex = r"\[/(\d)\]"
divide_matches = re.findall(divide_operations_regex, input)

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

for m in replace_matches:
    operations.append(Replace(m[0], m[3]))

class Oct(Operation):
    def execute(self, input: str) -> str:
        result = int(str(oct(int(input)))[2:])
        if result >= 10000:
            return input
        else:
            return str(result)

oct_operations_regex = r"\[oct\]"
oct_matches = re.search(oct_operations_regex, input)

if(oct_matches != None):
    operations.append(Oct())

class Bksp(Operation):
    def execute(self, input: str) -> str:
        if(len(input) == 1):
            return "0"
        else:
            return input[0:-1]
    
bksp_operations_regex = r"\[bksp\]"
bksp_matches = re.search(bksp_operations_regex, input)

if(bksp_matches != None):
    operations.append(Bksp())

explored_values = set()
to_explore_values = set({0})

while len(to_explore_values) > 0:
    popped = to_explore_values.pop()
    explored_values.add(popped)

    for i in operations:
        result = int(i.execute(str(popped)))
        if not result in explored_values:
            to_explore_values.add(result)

print(sum(explored_values))