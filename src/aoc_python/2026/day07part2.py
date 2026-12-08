from aoc_python.common.file_ops import load_lines, load_chars
import re
import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, Eq, solve

data = load_lines(2026, "day07")

class Position:
    def __init__(self, name):
        self.name = name

class AbsolutePosition(Position):
    def __init__(self, name, x, y):
        super().__init__(name)
        self.x = x
        self.y = y

    def __str__(self):
        return f"{self.name} is at {self.x},{self.y}"

    __repr__ = __str__

class RelativePosition(Position):
    def __init__(self, name, frm, x_from, y_from):
        super().__init__(name)
        self.x_from = x_from
        self.y_from = y_from
        self.frm = frm

    def __str__(self):
        return f"{self.name} is {self.x_from},{self.y_from} from {self.frm}"

    __repr__ = __str__

class BetweenPosition(Position):
    def __init__(self, name, a, b):
        super().__init__(name)
        self.a = a
        self.b = b

    def __str__(self):
        return f"{self.name} is between {self.a} and {self.b}"

    __repr__ = __str__

instructions = []
found_locations = {}
possible_locations = set()

for row in data:
    if "at" in row:
        m = re.match(r"(\S+) is at (\d+),(\d+)", row)
        name = m.groups()[0]
        x = int(m.groups()[1])
        y = int(m.groups()[2])
        instructions.append(AbsolutePosition(name, x,y))
        found_locations[name] = (x,y)

    if "from" in row:
        m = re.match(r"(\S+) is (.+),(.+) from (\S+)", row)
        name = m.groups()[0]
        instructions.append(RelativePosition(name, m.groups()[3], int(m.groups()[1]), int(m.groups()[2])))

    if "between" in row:
        m = re.match(r"(\S+) is between (\S+) and (\S+)", row)
        name = m.groups()[0]
        instructions.append(BetweenPosition(name, m.groups()[1], m.groups()[2]))

def insert(pos):
    instructions.append(pos)

for row in data:
    if "at" in row:
        m = re.match(r"(\S+) is at (\d+),(\d+)", row)
        name = m.groups()[0]
        possible_locations.add(name)
        x = int(m.groups()[1])
        y = int(m.groups()[2])
        insert(AbsolutePosition(name, x,y))
        found_locations[name] = (x,y)

    if "from" in row:
        m = re.match(r"(\S+) is (.+),(.+) from (\S+)", row)
        name = m.groups()[0]
        possible_locations.add(name)
        frm = m.groups()[3]
        possible_locations.add(frm)
        insert(RelativePosition(name, frm, int(m.groups()[1]), int(m.groups()[2])))

    if "between" in row:
        m = re.match(r"(\S+) is between (\S+) and (\S+)", row)
        name = m.groups()[0]
        possible_locations.add(name)
        a = m.groups()[1]
        possible_locations.add(a)
        b = m.groups()[2]
        possible_locations.add(b)
        insert(BetweenPosition(name, a, b))






# while len(found_locations) < 304:
#     for instruction in instructions:
#         if isinstance(instruction, RelativePosition):
#             if instruction.name in found_locations and not instruction.frm in found_locations:
#                 a = found_locations[instruction.name]
#                 found_locations[instruction.frm] = (a[0] - instruction.x_from, a[1] - instruction.y_from)
#                 print(f"Found {instruction.frm} - found {len(found_locations)} out of {len(possible_locations)}")
#             if instruction.frm in found_locations and not instruction.name in found_locations:
#                 a = found_locations[instruction.frm]
#                 found_locations[instruction.name] = (a[0] + instruction.x_from, a[1] + instruction.y_from)
#                 print(f"Found {instruction.name} - found {len(found_locations)} out of {len(possible_locations)}")
#         elif isinstance(instruction, BetweenPosition):
#             a = instruction.a
#             b = instruction.b
#             x = instruction.name

#             if not x in found_locations and a in found_locations and b in found_locations:
#                 a_location = found_locations[a]
#                 b_location = found_locations[b]
#                 found_locations[x] = ((a_location[0] + b_location[0]) // 2, (a_location[1] + b_location[1]) // 2)
#                 print(f"Found {x} - found {len(found_locations)} out of {len(possible_locations)}")
#             if x in found_locations and a in found_locations and not b in found_locations:
#                 x_location = found_locations[x]
#                 a_location = found_locations[a]
#                 found_locations[b] = (2 * x_location[0] - a_location[0], 2 * x_location[1] - a_location[1])
#                 print(f"Found {b} - found {len(found_locations)} out of {len(possible_locations)}")
#             if x in found_locations and not a in found_locations and b in found_locations:
#                 x_location = found_locations[x]
#                 b_location = found_locations[b]
#                 found_locations[a] = (2 * x_location[0] - b_location[0], 2 * x_location[1] - b_location[1])
#                 print(f"Found {a} - found {len(found_locations)} out of {len(possible_locations)}")

# print(found_locations)


x_equations = []
y_equations = []

# c, d, e = symbols('c d e')
# print(solve([Eq(d, c/2), Eq(d, e-3), Eq(e, (c+6)/2), Eq(e, d+3)], [d, e]))

ssx = {}
ssy = {}

for possible_location in possible_locations:
    ssx[possible_location] = symbols(possible_location)
    ssy[possible_location] = symbols(possible_location)

print(ssx)

for instruction in instructions:
    if isinstance(instruction, AbsolutePosition):
        x_equations.append(Eq(ssx[instruction.name], instruction.x))
    if isinstance(instruction, RelativePosition):
        x_equations.append(Eq(ssx[instruction.name], ssx[instruction.frm] + instruction.x_from))
    if isinstance(instruction, BetweenPosition):
        x_equations.append(Eq(ssx[instruction.name], (ssx[instruction.a] + ssx[instruction.b]) / 2))

for instruction in instructions:
    if isinstance(instruction, AbsolutePosition):
        y_equations.append(Eq(ssy[instruction.name], instruction.y))
    if isinstance(instruction, RelativePosition):
        y_equations.append(Eq(ssy[instruction.name], ssy[instruction.frm] + instruction.y_from))
    if isinstance(instruction, BetweenPosition):
        y_equations.append(Eq(ssy[instruction.name], (ssy[instruction.a] + ssy[instruction.b]) / 2))

print(solve(x_equations))
print(solve(y_equations))

