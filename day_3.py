#!/usr/bin/env python

from get_input import get_input
from itertools import combinations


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
    grid = get_input(3).splitlines()
    trees = set(
        (x, y)
        for x in range(len(grid[0]))
        for y in range(len(grid))
        if grid[y][x] == TREE
    )
    num_of_squares = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        # Middle point
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        # Delta
        dx, dy = x2 - x1, y2 - y1

        # Calculate the remaining verticies
        c = (mx - dy/2, my + dx/2)
        d = (mx + dy/2, my - dx/2)

        if c in trees and d in trees:
            num_of_squares += 1

    return num_of_squares // 2

if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
