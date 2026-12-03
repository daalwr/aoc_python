from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2016, "day01")[0].split(", ")

def calc_new_facing(current_facing: int, instruction: str) -> str:
    if(instruction[0] == "R"):
        return current_facing + 1
    else:
        return current_facing - 1

def find_location():
    facing = 0
    x, y  = (0,0)
    visited_locations = {(0,0)}

    for i in data:
        facing = calc_new_facing(facing, i) % 4
        steps = int(i[1:])
        if(facing == 0):
            for _ in range(0, steps):
                y += 1
                if((x,y) in visited_locations):
                    return (x,y)
                visited_locations.add((x,y))
        if(facing == 1):
            for _ in range(0, steps):
                x += 1
                if((x,y) in visited_locations):
                    return (x,y)
                visited_locations.add((x,y))
        if(facing == 2):
            for _ in range(0, steps):
                y -= 1
                if((x,y) in visited_locations):
                    return (x,y)
                visited_locations.add((x,y))
        if(facing == 3):
            for _ in range(0, steps):
                x -= 1
                if((x,y) in visited_locations):
                    return (x,y)
                visited_locations.add((x,y))

answer = find_location()
print(abs(answer[0]) + abs(answer[1]))