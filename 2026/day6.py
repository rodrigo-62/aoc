import math
import sys
import time
from collections import deque
from pathlib import Path

DAY = int(Path(__file__).stem.removeprefix("day"))


def parse(raw: str):
    data = raw.strip().splitlines()
    lights = {}

    for line in data:
        id, aux = line.split("-")
        conn_list = aux.split(",")
        lights.setdefault(id, set()).update(conn_list)

    for id, conns in list(lights.items()):
        for c in conns:
            lights.setdefault(c, set()).add(id)

    return lights


def part_1(lights):
    corner = None
    for id, conns in list(lights.items()):
        if len(conns) == 2:
            corner = id, list(conns)
            break

    if corner:
        square_side_len = math.sqrt(len(lights))
        to_discard = {corner[0]}

        while square_side_len > 1:
            common = (lights[corner[1][0]] & lights[corner[1][1]]) - to_discard

            corner_id = next(iter(common))
            to_discard.add(corner_id)
            conns = list(lights[corner_id] - {corner[1][0], corner[1][1]})

            corner = corner_id, conns
            square_side_len -= 2

    return corner[0] if corner else None


def get_side_corners(lights, corners, side_len):
    for i in range(4):
        for j in range(4):
            if i > j:
                start, goal = corners[i], corners[j]
                queue = deque([[start]])
                visited = {start}

                while queue:
                    path = queue.popleft()
                    cur = path[-1]

                    if len(path) == side_len and cur == goal:
                        return corners[i], corners[j]

                    if len(path) > side_len:
                        continue

                    for n in lights[cur]:
                        if n not in visited:
                            visited.add(n)
                            queue.append(path + [n])
    return None


def part_2(lights):
    corners = set()
    for id, conns in list(lights.items()):
        if len(conns) == 2:
            corners.add(id)

    corners = list(corners)
    side_len = int(math.sqrt(len(lights)))
    c = get_side_corners(lights, corners, side_len)
    if not c:
        return -1

    c1, c2 = c
    distances = {}

    for start in [c1, c2]:
        visited = {start}
        queue = deque([[start]])

        while queue:
            path = queue.popleft()
            cur = path[-1]

            distances.setdefault(cur, []).append(len(path) - 1)

            for l in lights[cur]:
                if l not in visited:
                    visited.add(l)
                    queue.append(path + [l])

    # x + y = d1
    # (n - 1 - x) + y = d2

    pos: dict[str, tuple[str, str]] = {}
    for id, d in distances.items():
        y = (d[1] + d[0] - side_len + 1) // 2
        x = d[0] - y
        pos[id] = (x, y)

    ops = [
        lambda a, b: (a, b),
        lambda a, b: (b, a),
        lambda a, b: (-a, b),
        lambda a, b: (a, -b),
        lambda a, b: (b, -a),
        lambda a, b: (-b, a),
        lambda a, b: (-a, -b),
        lambda a, b: (-b, -a),
    ]

    diff = 29 - 47, 59 - 30  # actual difference between 1 and 2
    chosen_op = None

    for op in ops:
        pos1, pos2 = op(*pos["1"]), op(*pos["2"])
        diff2 = pos2[0] - pos1[0], pos2[1] - pos1[1]

        if diff[0] == diff2[0] and diff[1] == diff2[1]:
            chosen_op = op
            break

    if chosen_op:
        pos_t, pos1 = chosen_op(*pos["2026"]), chosen_op(*pos["1"])
        diff = pos_t[0] - pos1[0], pos_t[1] - pos1[1]
        return 47 + diff[0], 30 + diff[1]

    return None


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
