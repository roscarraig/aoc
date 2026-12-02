#!/usr/bin/env python3

import sys


def distance(a, b):
    pattern = 'roygbvroygbv'
    x = pattern.index(a)
    return pattern[x+1:].index(b) + 1


def __main__():
    with open(sys.argv[1], 'r') as fhan:
        program = fhan.readline().strip()
    current = 'r'
    part1 = 0
    part2 = 0
    retrace = 'rvbgyo'

    for x in program:
        part1 += distance(current, x)
        current = x

    print(f"Part 1: {part1}")

    pcopy = program

    for x in retrace:
        tmp = pcopy.replace(x, '')
        delta = len(pcopy) - len(tmp)
        if delta > 0:
            part2 += delta * 6
            if x != 'r':
                part2 += distance(lx, x) - 6
            lx = x
        pcopy = tmp

    print(f"Part 2: {part2}")


if __name__ == '__main__':
    __main__()
