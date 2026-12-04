#!/usr/bin/env python

from itertools import combinations
from get_input import get_input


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


def is_square(a, b, trees):
    x1, y1 = a
    x2, y2 = b

    # Middle point
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    # Delta
    dx, dy = x2 - x1, y2 - y1

    # Calculate the remaining verticies
    c = (mx - dy/2, my + dx/2)
    d = (mx + dy/2, my - dx/2)

    # If the remaining verticies exists, it is a square
    return c in trees and d in trees


def part_1():
    trees = get_all_trees()
    possible_pairs = [
        (a, b) for a, b in combinations(trees, 2) if is_diagonal(a, b)
    ]
    return sum(is_square(a, b, trees) for a, b in possible_pairs) // 2


def part_2():
    trees = get_all_trees()
    possible_pairs = combinations(trees, 2)
    return sum(is_square(a, b, trees) for a, b in possible_pairs) // 2

if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
