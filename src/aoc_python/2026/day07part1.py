from aoc_python.common.file_ops import load_lines, load_chars
import re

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

instructions = {}
found_locations = {}

for row in data:
    if "at" in row:
        m = re.match(r"(\S+) is at (\d+),(\d+)", row)
        name = m.groups()[0]
        x = int(m.groups()[1])
        y = int(m.groups()[2])
        instructions[name] = AbsolutePosition(name, x,y)
        found_locations[name] = (x,y)

    if "from" in row:
        m = re.match(r"(\S+) is (.+),(.+) from (\S+)", row)
        name = m.groups()[0]
        instructions[name] = RelativePosition(name, m.groups()[3], int(m.groups()[1]), int(m.groups()[2]))

    if "between" in row:
        m = re.match(r"(\S+) is between (\S+) and (\S+)", row)
        name = m.groups()[0]
        instructions[name] = BetweenPosition(name, m.groups()[1], m.groups()[2])


def find(name: str) -> tuple[int,int]:

    print(f"Find {name}")

    if name in found_locations:
        return found_locations[name]
    else:
        instruction = instructions[name]

        if isinstance(instruction, AbsolutePosition):
            result = (instruction.x, instruction.y)
            found_locations[instruction.name] = result
            return result
        elif isinstance(instruction, RelativePosition):
            other = find(instruction.frm)
            result = (other[0] + instruction.x_from, other[1] + instruction.y_from)
            found_locations[instruction.name] = result
            return result
        elif isinstance(instruction, BetweenPosition):
            a = find(instruction.a)
            b = find(instruction.b)
            result = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
            found_locations[instruction.name] = result
            return result
        else:
            raise "Something went wrong"
        

print(find("SHOVEL"))