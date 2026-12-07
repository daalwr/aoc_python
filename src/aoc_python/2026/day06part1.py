from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2027, "day06")

mapping = {}

for row in data:
    (left, right) = row.split("-")
    right_side_list = right.split(",")
    for i in right_side_list:
        if i in mapping:
            mapping[i].append(left)
        else:
            mapping[i] = [left]

        if left in mapping:
            mapping[left].append(i)
        else:
            mapping[left] = [i]

corners = {k for k,v in mapping.items() if len(v) == 2}
sides = {k for k,v in mapping.items() if len(v) == 3}

first_row = list()

first_corner = list(corners)[0]
first_row.append(first_corner)

first_side = mapping[first_corner][0]
first_row.append(first_side)

second_corner_found = False
current_side_element = first_side
while not second_corner_found:
    candidate_next_elements = mapping[current_side_element]
    for candidate_next_element in candidate_next_elements:
        candidate_points_to = mapping[candidate_next_element]
        if len(candidate_points_to) <= 3 and not candidate_next_element in first_row:
            first_row.append(candidate_next_element)
            current_side_element = candidate_next_element
            if(len(candidate_points_to) == 2):
                second_corner_found = True


grid = []
all_seen = set(first_row)

grid.append(first_row)

while len(all_seen) != len(mapping):
    new_row = []
    prev_row = grid[-1]
    for c in prev_row:
        for x in mapping[c]:
            if not x in all_seen:
                new_row.append(x)
                all_seen.add(x)
    grid.append(new_row)

width = len(grid) // 2
height = len(grid[0]) // 2

print(grid[width][height])