#!/usr/bin/env python

from get_input import get_input


GROUND = '.'
TREE = '#'


def get_squares(x, y, grid):
    if grid[y][x] == GROUND:
        return 0

    num_of_squares = 0
    steps = min(len(grid[0]) - x, len(grid) - y)

    for d in range(1, steps):
        if all(c == TREE for c in (
            grid[y+d][x+d],
            grid[y][x+d],
            grid[y+d][x],
        )):
            num_of_squares += 1

    return num_of_squares


def part_1():
    grid = get_input(3).splitlines()
    num_of_squares = 0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            num_of_squares += get_squares(x, y, grid)

    return num_of_squares


def part_2():
    pass

if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
