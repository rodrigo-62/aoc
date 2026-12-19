from collections import defaultdict
import re
import sys
import time
from pathlib import Path
from typing import DefaultDict

DAY = int(Path(__file__).stem.removeprefix("day"))

PATTERNS = {
    "absolute": re.compile(r"^(.+) is at (-?\d+),\s*(-?\d+)$"),
    "relative": re.compile(r"^(.+) is ([+-]?\d+),\s*([+-]?\d+) from (.+)$"),
    "between": re.compile(r"^(.+) is between (.+) and (.+)$"),
}


def parse(raw: str):
    return raw


def parse_1(raw: str):
    data = {}
    for line in raw.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        for type, pattern in PATTERNS.items():
            m = pattern.fullmatch(line)
            if not m:
                continue

            match type:
                case "absolute":
                    name, x, y = m.groups()
                    data[name] = {"type": type, "coords": (int(x), int(y))}
                case "relative":
                    name, dx, dy, ref = m.groups()
                    data[name] = {
                        "type": type,
                        "offset": (int(dx), int(dy)),
                        "ref": ref,
                    }
                case "between":
                    name, a, b = m.groups()
                    data[name] = {"type": type, "endpoints": (a, b)}
            break
    return data


def find_coords_rec(data, name):
    cur = data[name]
    match cur["type"]:
        case "absolute":
            return cur["coords"]
        case "relative":
            x, y = find_coords_rec(data, cur["ref"])
            res = (x + cur["offset"][0], y + cur["offset"][1])
            data[name] = {"type": "absolute", "coords": res}
            return res
        case "between":
            x1, y1 = find_coords_rec(data, cur["endpoints"][0])
            x2, y2 = find_coords_rec(data, cur["endpoints"][1])
            res = ((x1 + x2) // 2, (y1 + y2) // 2)
            data[name] = {"type": "absolute", "coords": res}
            return res


def part_1(data):
    data = parse_1(data)
    return find_coords_rec(data, "SHOVEL")


def find_coords(target, known, relative, between, visiting=None):
    if target in known:
        return known[target]

    if visiting is None:
        visiting = set()

    if target in visiting:
        return None

    visiting.add(target)

    try:
        entries = relative.get(target, ())
        for dx, dy, ref in entries:
            if ref in known:
                res = (dx + known[ref][0], dy + known[ref][1])
                known[target] = res
                return res

        for dx, dy, ref in entries:
            ref_coords = find_coords(ref, known, relative, between, visiting)
            if ref_coords is not None:
                res = (dx + ref_coords[0], dy + ref_coords[1])
                known[target] = res
                return res

        for a, b in between.get(target, ()):
            ca = find_coords(a, known, relative, between, visiting)
            if ca is None:
                continue

            cb = find_coords(b, known, relative, between, visiting)
            if cb is None:
                continue

            res = ((ca[0] + cb[0]) / 2, (ca[1] + cb[1]) / 2)
            known[target] = res
            return res

        for name, val in relative.items():
            for dx, dy, ref in val:
                if ref == target:
                    p = find_coords(name, known, relative, between, visiting)
                    if p is not None:
                        res = (p[0] - dx, p[1] - dy)
                        known[target] = res
                        return res

        for name, val in between.items():
            for a, b in val:
                if a == target:
                    cn = find_coords(name, known, relative, between, visiting)
                    if cn is None:
                        continue

                    cb = find_coords(b, known, relative, between, visiting)
                    if cb is None:
                        continue

                    res = (cn[0] * 2 - cb[0], cn[1] * 2 - cb[1])
                    known[target] = res
                    return res

                if b == target:
                    cn = find_coords(name, known, relative, between, visiting)
                    if cn is None:
                        continue

                    ca = find_coords(a, known, relative, between, visiting)
                    if ca is None:
                        continue

                    res = (cn[0] * 2 - ca[0], cn[1] * 2 - ca[1])
                    known[target] = res
                    return res

        return None
    finally:
        visiting.remove(target)


def part_2(data):
    known = {}
    relative = {}
    between = {}

    for line in data.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        for type, pattern in PATTERNS.items():
            m = pattern.fullmatch(line)
            if not m:
                continue

            match type:
                case "absolute":
                    name, x, y = m.groups()
                    known[name] = (int(x), int(y))
                case "relative":
                    name, dx, dy, ref = m.groups()
                    relative.setdefault(name, []).append((int(dx), int(dy), ref))
                case "between":
                    name, a, b = m.groups()
                    between.setdefault(name, []).append((a, b))
            break

    return find_coords("X", known, relative, between)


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
