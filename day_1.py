#!/usr/bin/env python

from collections import Counter
from math import prod
from get_input import get_input


def part_1():
    return prod(int(i) for i, _ in Counter(get_input(1).splitlines()).most_common(3))


def part_2():
    return prod((int(i) for i ,_ in Counter(get_input(1).splitlines()).most_common()[-3:]))


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
