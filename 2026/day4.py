import sys
import time
from pathlib import Path

DAY = int(Path(__file__).stem.removeprefix("day"))

# one bar code per line
# colors: r, o, y, g, b, v
# parts of the codes cannot be read, e.g. "o??v???y"
# printer chargers money per instruction (not based on the length of the barcode)
# instruction = single color
# printing "rgbrgbrgbr" with the instructions "rgbrgbrgbr" would be expensive
# providing it with "rgb" will repeat that sequence until the length is reached
# so the fewest instructions in this case is 3 ("rgb")
# "?rv" has an illegible color
# it wasn't important anyway, so it can be any color you like
# but "vr" would be more effient - two instructions ("vr" * 1.5 to get the desired length)
# "o??v???y" -> "ovyvoovy" = "ovyvo" + ovy..."" => minimum of 5 instructions
# "??bg?v??" -> "bvbg" + "bv.." => minimum of 4 instructions
# "??b?????" => minimum 1 instruction : "bbbb..."
# "????" -> any color "rrrr" => 1 instruction


def parse(raw: str):
    return raw.strip().splitlines()


def aux_check_jump(code, start, k) -> bool:
    aux = start
    aux2 = "?"  # comparison needs two non-"?" values
    # aux2 is like the first non-"?" of the jump sequence

    while aux < len(code):
        if code[aux] == "?":
            aux += k
            continue

        if aux2 == "?":
            aux2 = code[aux]
        elif aux2 != code[aux]:
            return False

        aux += k

    return True


def check_k(code, k):
    for c in range(k):
        if not aux_check_jump(code, c, k):
            return False
    return True


def part_1(data):
    total = 0
    for code in data:
        for k in range(1, len(code) + 1):
            if check_k(code, k):
                total += k
                break

    return total


def part_2(data):
    long_long_barcode = "".join(data)
    return part_1([long_long_barcode])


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
