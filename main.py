"""64-Maze Blitz: fastest Python solver.

For each maze in a batch, find the fewest steps from 'S' to 'E'
(4-directional, through open cells), or -1 when 'E' cannot be reached.

Dual mode:
- grading: reads the single /input/<id>.in file, writes /output/<id>.out
- sample check: reads stdin, prints the answers to stdout

Pure Python 3.13 standard library, no network, fully deterministic.
"""

import os
import sys
from collections import deque
from pathlib import Path


def shortest(rows, r, c):
    """Breadth-first search on the flat grid; returns the S->E distance."""
    grid = b"".join(rows)
    n = r * c
    s = grid.find(b"S")
    e = grid.find(b"E")
    if s < 0 or e < 0:
        return -1
    seen = bytearray(n)
    seen[s] = 1
    q = deque([s])
    dist = 0
    while q:
        for _ in range(len(q)):
            u = q.popleft()
            if u == e:
                return dist
            ur, uc = divmod(u, c)
            if ur > 0:
                v = u - c
                if not seen[v] and grid[v] != 35:  # '#'
                    seen[v] = 1
                    q.append(v)
            if ur + 1 < r:
                v = u + c
                if not seen[v] and grid[v] != 35:
                    seen[v] = 1
                    q.append(v)
            if uc > 0:
                v = u - 1
                if not seen[v] and grid[v] != 35:
                    seen[v] = 1
                    q.append(v)
            if uc + 1 < c:
                v = u + 1
                if not seen[v] and grid[v] != 35:
                    seen[v] = 1
                    q.append(v)
        dist += 1
    return -1


def solve_all(data: bytes):
    tokens = data.split()
    if not tokens:
        return []
    t = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(t):
        r = int(tokens[pos])
        c = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + r]
        pos += r
        answers.append(str(shortest(rows, r, c)))
    return answers


def main() -> None:
    input_dir = Path("/input")
    in_files = []
    if input_dir.is_dir():
        in_files = sorted(p for p in input_dir.iterdir()
                          if p.is_file() and p.suffix == ".in")
    if in_files:
        in_path = in_files[0]
        answers = solve_all(in_path.read_bytes())
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / (in_path.stem + ".out")).write_text(
            "\n".join(answers) + "\n", encoding="utf-8")
    else:
        answers = solve_all(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(answers) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
