#!/usr/bin/env python

from get_input import get_input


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
    steps = 0
    current_color = 0

    for next_color_id in get_input(2):
        steps += get_distance(current_color, COLORS[next_color_id])
        current_color = COLORS[next_color_id]

    return steps


def part_2():
    return len(get_input(2)) * 6 - 5


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
