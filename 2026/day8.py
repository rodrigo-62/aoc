import math
import sys
import time
from pathlib import Path

DAY = int(Path(__file__).stem.removeprefix("day"))


def parse(raw: str):
    data = [line.split(":")[1].strip() for line in raw.strip().splitlines()]
    return data[0], int(data[1]), int(data[2])


def part_1(data):
    seed, start, passlen = data

    i, j = 0, 0
    extended_seed = seed
    while len(extended_seed) < start + passlen:
        extended_seed += extended_seed[i : j + 1][::-1]
        i += 1
        j = i * 2

    return extended_seed[start - 1 : start - 1 + passlen]


def part_2(data):
    seed, start, passlen = data
    start += 100000000000000

    # calculate number of iterations needed
    needed = start + passlen - len(seed)
    n_iter = (math.isqrt(1 + 8 * needed) - 1) // 2
    if n_iter * (n_iter + 1) // 2 < needed:
        n_iter += 1

    # get the only part from the beginning that is needed
    step = 1
    ext = list(seed)
    target_len = n_iter * 2 - 1

    while len(ext) < target_len:
        ext.extend(ext[step - 1 : 2 * step - 1][::-1])
        step += 1

    virtual_len = len(seed) + n_iter * (n_iter + 1) // 2

    # reconstruct the end
    aux, aux2 = target_len, target_len - n_iter
    last_needed_len = virtual_len - start + 1
    last = []

    while len(last) < last_needed_len:
        last[:0] = reversed(ext[aux2:aux])
        aux2 -= 1
        aux -= 2

    offset = len(last) - last_needed_len
    print(offset)
    return "".join(last[offset : offset + passlen])


def run(label: str, func, raw: str):
    print(f"-> {label}")
    data = parse(raw)
    start = time.perf_counter()
    result = func(data)
    elapsed = time.perf_counter() - start
    print(f"Result = {result}")
    print(f"Runtime = {elapsed * 1000:.2f}ms\n")


if __name__ == "__main__":
    base_dir = Path(__file__).parent
    use_sample = "--sample" in sys.argv
    name = f"day{DAY:02d}_sample.txt" if use_sample else f"day{DAY:02d}.txt"
    raw = (base_dir / "input" / name).read_text(encoding="utf-8")

    run("Part 1", part_1, raw)
    run("Part 2", part_2, raw)
