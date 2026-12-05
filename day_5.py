#!/usr/bin/env python

from itertools import product
import re
from get_input import get_input


def press(prev, btn):
    btn = btn[1:-1]
    if btn.startswith("*"):
        return prev * int(btn[1:])
    if btn.startswith("/"):
        return prev // int(btn[1:])
    if "->" in btn:
        return int(str(prev).replace(btn[0], btn[-1]))
    if btn == "oct":
        return int(str(oct(prev))[2:])
    if btn == "bksp":
        return prev // 10
    return 10*prev + int(btn)


def find_all_sequences(btns):
    stack = [0]
    nums = set()

    while stack:
        current = stack.pop()
        for btn in btns:
            n = press(current, btn)

            if len(str(n)) > 4:
                continue
            if n in nums:
                continue

            nums.add(n)
            stack.append(n)

    return nums


def part_1():
    btns = re.findall(r"\[[^\]]*\]", get_input(5))
    return sum(set(press(press(press(0, a), b), c) for a, b, c in product(btns, repeat=3)))


def part_2():
    btns = re.findall(r"\[[^\]]*\]", get_input(5))
    return sum(find_all_sequences(btns))


if __name__ == "__main__":
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")
