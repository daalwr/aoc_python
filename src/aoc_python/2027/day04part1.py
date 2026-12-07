from aoc_python.common.file_ops import load_lines, load_chars

data = load_lines(2027, "day04")

print(data)

def recursive_step(input: str, valid: list[str]) -> list[str]:
    # print(f"input= {input}")
    if len(input) == 1:
        if input == "?":
            return valid
        else:
            return input
    elif input[0] != "?":
        result = []
        for x in recursive_step(input[1:], valid):
            result.append(f"{input[0]}{x}")
        return result
    else:
        result = []
        for colour in valid:
            for substring in recursive_step(input[1:], valid):
                result.append(f"{colour}{substring}")
        return result


def kickoff(input: str):
    valid = list(filter(lambda x: x != "?", ''.join(set(input))))
    if len(valid) == 0:
        return ["r" * len(input)]
    else:
        return recursive_step(input, valid)

# print(recursive_step("abc"))

def score(input: str) -> int:
    length = len(input)
    for x in range(1, length + 1):
        # print(f"testing {x}")
        candidate = input[0:x]
        # print(f"candidate: {candidate}")
        long_version = candidate * 100
        chopped = long_version[0:length]
        # print(chopped)
        if chopped == input:
            # print(f"answer = {x} with {candidate}")
            return x
    return length


count = 0
for i in range(0, len(data)):
    row = data[i]
    candidates = kickoff(row)
    # print(candidates)
    scores = [score(x) for x in candidates]
    best = min(scores)
    # print(f"best score for {row} was {best}")
    count += best
    print(f"completed row{i} of {len(data)}")

print(count)