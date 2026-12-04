#!/usr/bin/env python

from itertools import combinations
from get_input import get_input


GROUND = '.'
TREE = '#'


def get_all_trees():
    grid = get_input(3).splitlines()
    return set(
        (x, y)
        for x in range(len(grid[0]))
        for y in range(len(grid))
        if grid[y][x] == TREE
    )


def is_diagonal(a, b):
    x1, y1 = a
    x2, y2 = b
    return a != b and abs(x1 - x2) == abs(y1 - y2)


def get_squares(possible_pairs, trees):
    num_of_squares = 0

    for (x1, y1), (x2, y2) in possible_pairs:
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


def part_1():
    trees = get_all_trees()
    possible_pairs = [
        (a, b) for a, b in combinations(trees, 2) if is_diagonal(a, b)
    ]
    return get_squares(possible_pairs, trees)


def part_2():
    trees = get_all_trees()
    possible_pairs = combinations(trees, 2)
    return get_squares(possible_pairs, trees)

if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
