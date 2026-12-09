"""64-Maze Blitz solver - a make.fun entry.

Reads every /input/<id>.in file: line 1 is T, the number of mazes; each maze
starts with "R C" followed by R rows of C characters ('.' open, '#' wall,
'S' start, 'E' exit). For each maze it writes one line to /output/<id>.out:
the minimum number of 4-directional steps from S to E, or -1 if unreachable.

Breadth-first search over a flat index space, with the grid kept as the raw
token list so parsing and walking stay cheap.
"""

import os
from collections import deque

WALL = 35  # ord('#')


def solve_tokens(tokens, pos):
    """Solve one maze starting at tokens[pos] == R. Returns (answer, next_pos)."""
    rows = int(tokens[pos])
    cols = int(tokens[pos + 1])
    pos += 2
    # bytes rows: indexing yields ints, so wall tests compare against WALL
    grid = [row.encode() for row in tokens[pos:pos + rows]]
    pos += rows

    start = -1
    goal = -1
    for r in range(rows):
        row = grid[r]
        s = row.find(b"S")
        if s != -1:
            start = r * cols + s
        e = row.find(b"E")
        if e != -1:
            goal = r * cols + e
    if start == -1 or goal == -1:
        return -1, pos

    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        d = dist[cur] + 1
        r, c = divmod(cur, cols)
        # up
        if r > 0:
            nxt = cur - cols
            if dist[nxt] == -1 and grid[r - 1][c] != WALL:
                if nxt == goal:
                    return d, pos
                dist[nxt] = d
                queue.append(nxt)
        # down
        if r + 1 < rows:
            nxt = cur + cols
            if dist[nxt] == -1 and grid[r + 1][c] != WALL:
                if nxt == goal:
                    return d, pos
                dist[nxt] = d
                queue.append(nxt)
        # left
        if c > 0:
            nxt = cur - 1
            if dist[nxt] == -1 and grid[r][c - 1] != WALL:
                if nxt == goal:
                    return d, pos
                dist[nxt] = d
                queue.append(nxt)
        # right
        if c + 1 < cols:
            nxt = cur + 1
            if dist[nxt] == -1 and grid[r][c + 1] != WALL:
                if nxt == goal:
                    return d, pos
                dist[nxt] = d
                queue.append(nxt)
    return -1, pos


def solve_file(text):
    tokens = text.split()
    if not tokens:
        return []
    total = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(total):
        answer, pos = solve_tokens(tokens, pos)
        answers.append(str(answer))
    return answers


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "r", encoding="utf-8") as fh:
            answers = solve_file(fh.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(answers) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
