"""Fastest-path solver for 64-Maze Blitz.

Reads a batch of grid mazes and writes, one line per maze, the minimum
number of 4-directional steps from 'S' to 'E' (-1 when unreachable).

Grading mode: reads the single batch file in /input and writes the
answers to /output/<same id>.out. When /input holds no batch file, it
falls back to reading stdin and writing stdout (the brief's sample
check), so `python3 main.py < sample.txt` works too.

Pure Python 3.13 standard library. Speed comes from a flat grid padded
with walls plus a layer-by-layer breadth-first search that marks visited
cells as walls, so each neighbour test is a single byte comparison.
"""

import os
import sys

WALL = 35  # ord('#')
EXIT = 69  # ord('E')
START = 83  # ord('S')


def solve_one(grid, start, goal, width):
    """Shortest S->E distance by BFS over the padded flat grid.

    `grid` is a mutable bytearray; visited cells are overwritten with
    WALL, so a neighbour is enterable exactly when its byte is not WALL.
    """
    wall = WALL
    grid[start] = wall
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            q = p - width
            if grid[q] != wall:
                if q == goal:
                    return dist
                grid[q] = wall
                append(q)
            q = p + width
            if grid[q] != wall:
                if q == goal:
                    return dist
                grid[q] = wall
                append(q)
            q = p - 1
            if grid[q] != wall:
                if q == goal:
                    return dist
                grid[q] = wall
                append(q)
            q = p + 1
            if grid[q] != wall:
                if q == goal:
                    return dist
                grid[q] = wall
                append(q)
        frontier = nxt
    return -1


def solve(data):
    """Solve every maze in one input batch; return the answer text."""
    toks = data.split()
    if not toks:
        return ""
    t = int(toks[0])
    i = 1
    out = []
    append = out.append
    for _ in range(t):
        rows = int(toks[i])
        cols = int(toks[i + 1])
        i += 2
        width = cols + 2
        grid = bytearray(b"#" * (width * (rows + 2)))
        start = -1
        goal = -1
        base = width + 1
        for _ in range(rows):
            row = toks[i]
            i += 1
            grid[base:base + cols] = row
            j = row.find(START)
            if j >= 0:
                start = base + j
            j = row.find(EXIT)
            if j >= 0:
                goal = base + j
            base += width
        append(str(solve_one(grid, start, goal, width)))
    return "\n".join(out) + "\n"


def main():
    in_name = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is not None:
        with open("/input/" + in_name, "rb") as f:
            data = f.read()
        text = solve(data)
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        out_name = in_name[:-3] + ".out"
        with open("/output/" + out_name, "wb") as f:
            f.write(text.encode())
    else:
        text = solve(sys.stdin.buffer.read())
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
