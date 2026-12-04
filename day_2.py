#!/usr/bin/env python

from get_input import get_input
from functools import reduce


COLORS = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}


def get_distance(from_, to):
    return (to - from_) % 6 or 6


def part_1():
    return reduce(lambda a, b: a + get_distance(a, b), [0] + [COLORS[c] for c in get_input(2)])


def part_2():
    return len(get_input(2)) * 6 - 5


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
