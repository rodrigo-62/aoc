import sys
import time
from pathlib import Path


def parse(raw: str):
    return raw.splitlines()


def part_1(data):
    counter = {}
    for line in data:
        if line in counter:
            counter[line] += 1
        else:
            counter[line] = 1

    t = 1
    r = sorted(counter.items(), key=lambda a: a[1], reverse=True)
    for i in range(3):
        t *= int(r[i][0])
    return t


def part_2(data):
    # just set reverse to false in part 1
    pass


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
    input_file = base_dir / "input" / ("day1_sample.txt" if use_sample else "day1.txt")

    raw = input_file.read_text(encoding="utf-8")
    data = parse(raw)

    run("Part 1", part_1, data)
    run("Part 2", part_2, data)
