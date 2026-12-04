#!/usr/bin/env python

from itertools import combinations
from get_input import get_input


def split_into_chunks(list_, size):
    return [list_[i:i+size] for i in range(0, len(list_), size)]


def are_chunks_equal(chunk_a, chunk_b):
    # Pad the rightmost chunk if its not equal to the other in length
    chunk_b += "?" * (len(chunk_a) - len(chunk_b))

    for a, b in zip(chunk_a, chunk_b):
        if a != "?" and b != "?" and a != b:
            return False
    return True


def get_instruction_count(code):
    for i in range(1, len(code)):
        chunks = split_into_chunks(code, i)
        if all(are_chunks_equal(a, b) for a, b in combinations(chunks, 2)):
            return i
    return len(code)


def part_1():
    codes = get_input(4).splitlines()
    return sum(get_instruction_count(code) for code in codes)


def part_2():
    code = get_input(4).replace("\n", "")
    return get_instruction_count(code)


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
