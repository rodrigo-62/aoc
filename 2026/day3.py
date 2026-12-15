import sys
import time
from pathlib import Path

DAY = 3


def parse(raw: str):
    return [line for line in raw.splitlines() if line.strip()]


def part_1(data):
    total_rows = len(data)
    total_cols = len(data[0])

    squares = 0
    for row in range(total_rows):
        for col in range(total_cols):
            if data[row][col] == "#":
                for k in range(1, min(total_rows - row, total_cols - col)):
                    if (
                        data[row + k][col + k] == "#"
                        and data[row + k][col] == "#"
                        and data[row][col + k] == "#"
                    ):
                        squares += 1
    return squares


def part_2(data):
    rows = len(data)
    cols = len(data[0])
    trees = {(r, c) for r in range(rows) for c in range(cols) if data[r][c] == "#"}

    squares = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            vec = r2 - r1, c2 - c1
            if (
                vec[0] > 0
                and vec[1] >= 0
                and (r1 + vec[1], c1 - vec[0]) in trees
                and (r2 + vec[1], c2 - vec[0]) in trees
            ):
                squares += 1

    return squares


def run(label: str, func, arg):
    print(f"-> {label}")
    start = time.perf_counter()
    result = func(arg)
    elapsed = time.perf_counter() - start
    print(f"Result = {result}")
    print(f"Runtime = {elapsed:.4f}s\n")


if __name__ == "__main__":
    base_dir = Path(__file__).parent
    use_sample = "--sample" in sys.argv
    input_file = (
        base_dir / "input" / (f"day{DAY}_sample.txt" if use_sample else f"day{DAY}.txt")
    )

    raw = input_file.read_text(encoding="utf-8")
    data = parse(raw)

    run("Part 1", part_1, data)
    run("Part 2", part_2, data)
