import sys
import time
from collections import Counter
from pathlib import Path


def parse(raw: str) -> list[str]:
    return [line for line in raw.splitlines() if line.strip()]


def part_1(data):
    seq = ["r", "o", "y", "g", "b", "v"]

    pos = "r"
    r = 0
    for c in data[0]:
        cur_idx = seq.index(pos)
        c_idx = seq.index(c)
        if cur_idx == c_idx:
            r += len(seq)
        else:
            r += (c_idx - cur_idx) % len(seq)
        pos = c

    return r


def part_2(data: list[str]):
    mapping = {"r": "g", "o": "b", "y": "c", "g": "d", "b": "e", "v": "f"}
    reverse_mapping = {v: k for k, v in mapping.items()}
    table = str.maketrans(mapping)
    reverse_table = str.maketrans(reverse_mapping)

    r = "".join(sorted(data[0].translate(table), reverse=True)).translate(reverse_table)
    return part_1([r])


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
    input_file = base_dir / "input" / ("day2_sample.txt" if use_sample else "day2.txt")

    raw = input_file.read_text(encoding="utf-8")
    data = parse(raw)

    run("Part 1", part_1, data)
    run("Part 2", part_2, data)
