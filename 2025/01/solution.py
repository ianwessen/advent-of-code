import os

INPUT = os.path.join(os.path.dirname(__file__), "input.txt")


def parse(path):
    with open(path) as f:
        return f.read().splitlines()

from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))


def part1(data):
    rotations = [(line[0], int(line[1:])) for line in data]

    dial_position = 50
    count = 0

    for direction, amount in rotations:
        if direction == "L":
            dial_position = (dial_position - amount) % 100
        else:
            dial_position = (dial_position + amount) % 100
        if dial_position == 0:
            count += 1

    return count

DIAL_SIZE = 100
INITIAL_DIAL_POSITION = 50

def part2(data):
    rotations = [(line[0], int(line[1:])) for line in data]

    dial_position = INITIAL_DIAL_POSITION
    pass_by_zero_count = 0

    for direction, amount in rotations:
        starting_position = dial_position
        zero_passes = 0
        full_loops = amount // DIAL_SIZE
        leftover = amount % DIAL_SIZE

        if direction == "L":
            if starting_position == 0:
                zero_passes = full_loops
            else:
                zero_passes = full_loops + (1 if leftover >= starting_position else 0)
            dial_position = (dial_position - amount) % DIAL_SIZE
            pass_by_zero_count += zero_passes
        else:
            if starting_position == 0:
                zero_passes = full_loops
            else:                 
                zero_passes = full_loops + (1 if leftover >= (DIAL_SIZE - starting_position) else 0)
            dial_position = (dial_position + amount) % DIAL_SIZE
            pass_by_zero_count += zero_passes

    return pass_by_zero_count

if __name__ == "__main__":
    lines = parse(INPUT)
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
