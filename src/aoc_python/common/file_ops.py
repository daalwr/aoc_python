def load_lines(year: int, filename: str) -> list[str]:
    with open(f"inputs/{year}/{filename}.txt") as file:
        data = file.read().splitlines()
        return data


def load_chars(year: int, filename: str) -> list[str]:
    with open(f"inputs/{year}/{filename}.txt") as file:
        data = list(file.read())
        return data