def get_input(day):
    filename = f"inputs/day_{day}.txt"
    with open(filename, "r") as f:
        content = f.read()
    return content