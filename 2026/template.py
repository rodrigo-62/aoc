import sys
import time
from pathlib import Path

DAY = 1


def parse(raw: str):
    return [line for line in raw.splitlines() if line.strip()]


def part_1(data):
    pass


def part_2(data):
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
    input_file = (
        base_dir / "input" / (f"day{DAY}_sample.txt" if use_sample else f"day{DAY}.txt")
    )

    raw = input_file.read_text(encoding="utf-8")
    data = parse(raw)

    run("Part 1", part_1, data)
    run("Part 2", part_2, data)
