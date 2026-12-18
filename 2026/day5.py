import sys
import time
from collections import deque
from pathlib import Path

DAY = int(Path(__file__).stem.removeprefix("day"))


def parse(raw: str):
    data = raw.strip().splitlines()
    inst = set()
    parts = data[0].split()
    for part in parts:
        match part[1]:
            case "*":
                inst.add(("*", int(part[2:-1])))
            case "/":
                inst.add(("/", int(part[2:-1])))
            case "o":
                inst.add(("oct", oct))
            case "b":
                inst.add(("bksp", bksp))
            case _:
                if "->" in part[1:-1]:
                    a, b = part[1:-1].split("->")
                    inst.add(("->", (a, b)))
                else:
                    inst.add(("n", part[1:-1]))
    return inst


# [A] replaces the displayed value with the number A
# [*A] multiplies the displayed val by A
# [/A] divides the displayed val by A, rounded down
# [A->B] replaces all instances of A in the displayed val wit B (101; 1->8; 808)
# [oct] replaces the displayed val with the digits of its octal representation
# [bksp] removes the rightmost digit (26; bksp; 2; bksp; 0)


def oct(number: int) -> int:
    if number == 0:
        return 0

    sign = "-" if number < 0 else ""
    number = abs(number)
    digits = []

    while number > 0:
        number, remainder = divmod(number, 8)
        digits.append(str(remainder))

    return int(sign + "".join(reversed(digits)))


def bksp(number: int) -> int:
    if number < 10 and number > -10:
        return 0
    return int(str(number)[0:-1])


def apply_inst(inst, base: int) -> int:
    match inst[0]:
        case "*":
            return base * inst[1]
        case "/":
            return base // inst[1]
        case "oct":
            return oct(base)
        case "bksp":
            return bksp(base)
        case "->":
            return int(str(base).replace(inst[1][0], inst[1][1]))
        case "n":
            return int(str(base) + inst[1])
    return 0


def part_1(inst):
    visited = {0}
    queue = deque([(0, 0)])

    while queue:
        val, depth = queue.popleft()

        if depth == 3:
            continue

        for i in inst:
            aux = apply_inst(i, val)
            if aux not in visited:
                visited.add(aux)
                queue.append((aux, depth + 1))

    return sum(visited)


def part_2(inst):
    visited = {0}
    queue = deque([0])

    while queue:
        val = queue.popleft()
        for i in inst:
            aux = apply_inst(i, val)
            if len(str(abs(aux))) < 5 and aux not in visited:
                visited.add(aux)
                queue.append(aux)

    return sum(visited)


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
