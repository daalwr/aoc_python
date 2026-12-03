def load_lines(filename: str) -> list[str]:
    with open(f"input/{filename}") as file:
        data = file.read().splitlines()
        return data


def load_chars(filename: str) -> list[str]:
    with open(f"input/{filename}") as file:
        data = list(file.read())
        return data