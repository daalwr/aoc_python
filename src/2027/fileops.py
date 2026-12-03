def loadfile(filename: str) -> list[str]:
    with open(f"input/{filename}") as file:
        data = file.read().splitlines()
        return data