import sys
import time
from pathlib import Path

DAY = int(Path(__file__).stem.removeprefix("day"))


def parse(raw: str):
    return raw.strip().splitlines()


TRACES = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}

DIRECTIONS = {"U": (-1, 0, "D"), "D": (1, 0, "U"), "L": (0, -1, "R"), "R": (0, 1, "L")}

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def candidates(board, i, j):
    must, cannot = set(), set()

    # e.g. (U, (-1, 0, "D"))
    # neighbour above (U) = F (which connects Down and Right - "DR")
    # TRACES["F"] = "DR"
    # "D" is in "DR", so F (the position above) connects to this position under it
    # must.add("U")  # this position has to connect up

    for direction, (di, dj, point_back_to_cur) in DIRECTIONS.items():
        neighbor = board[i + di][j + dj]
        if neighbor == ".":  # unknown
            continue

        neighbor_directions = TRACES.get(neighbor, "")
        if point_back_to_cur in neighbor_directions:
            must.add(direction)  # if the neighbor points to the current position
        else:  # then the current position cannot connect on that side
            cannot.add(direction)

    # e.g. # # #
    #      F ? .
    #      # . .
    #
    # must   = {L}
    # cannot = {U}
    # return ["-", "7"]  # does not "J" for example because it cannot have "U"

    options = []
    for trace, dirs in TRACES.items():
        # trace directions contain the "must directions"
        # trace directions must not contain any "cannot directions"
        if must <= set(dirs) and not cannot & set(dirs):
            options.append(trace)

    return options


def part_1(data):
    h, w = len(data), len(data[0])

    board = []
    board.append(["#"] * (w + 2))
    for line in data:
        board.append(["#"] + list(line) + ["#"])
    board.append(["#"] * (w + 2))

    changed = True
    while changed:
        changed = False
        for i in range(1, h + 1):
            for j in range(1, w + 1):
                if board[i][j] != ".":
                    continue
                options = candidates(board, i, j)
                if len(options) == 1:
                    board[i][j] = options[0]
                    changed = True

    # for l in board:
    #     print(l)

    total_cost = 0
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            total_cost += COST.get(board[i][j], 0) * (i + 1000 * (j - 1))

    return total_cost, board


def check_goal(board, h, w):
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            if board[i][j] == ".":
                return (i, j)
    return None


def loop_is_possible(board):
    traces = [
        (i, j) for i, row in enumerate(board) for j, pos in enumerate(row) if pos != "#"
    ]
    checked = set()

    for start in traces:
        if start in checked or board[start[0]][start[1]] == ".":
            continue

        seen = {start}
        stack = [start]
        closed = True

        while stack:
            i, j = stack.pop()
            for direction in TRACES[board[i][j]]:
                di, dj, _ = DIRECTIONS[direction]
                nxt = (i + di, j + dj)
                if board[nxt[0]][nxt[1]] == ".":
                    closed = False  # this group can still grow
                elif nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)

        if closed:  # a finished loop must contain everything
            return len(seen) == len(traces)
        checked |= seen  # in-place union

    return True


def part_2(data):
    _, board = part_1(data)
    h, w = len(data), len(data[0])

    def dfs(board_copy):
        _, board_copy = part_1(["".join(row[1:-1]) for row in board_copy[1:-1]])
        if not loop_is_possible(board_copy):
            return None

        res = check_goal(board_copy, h, w)
        if res is None:  # completed board
            return board_copy

        i, j = res
        options = candidates(board_copy, i, j)
        if len(options) == 0:  # dead end
            return

        for o in options:
            board_copy[i][j] = o  # apply change
            b = dfs([row[:] for row in board_copy])  # copy the rows too
            if b is not None:
                return b  # pass the solution up

    completed_board = dfs(board)

    return part_1(["".join(row[1:-1]) for row in completed_board[1:-1]])


def run(label: str, func, raw: str):
    print(f"-> {label}")
    data = parse(raw)
    start = time.perf_counter()
    result = func(data)[0]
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
