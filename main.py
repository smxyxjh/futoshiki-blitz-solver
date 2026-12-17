#!/usr/bin/env python3
"""Futoshiki solver: Latin square plus inequality constraints.

Reads every /input/<id>.in batch and writes /output/<id>.out.
With no input files it reads one batch from stdin and prints it,
which is how the public sample is checked.
"""
import os
import sys
sys.setrecursionlimit(10000)


def solve_one(n, grid, less):
    """Return the solved grid (list of lists) for one puzzle.

    less[i] is a list of cells that must be greater than cell i,
    greater[i] the cells that must be smaller than cell i.
    Cells are indexed i = r * n + c.
    """
    greater = [[] for _ in range(n * n)]
    for a, outs in enumerate(less):
        for b in outs:
            greater[b].append(a)

    # Longest inequality chains bound each cell: a cell with a chain
    # of k smaller cells behind it is at least k + 1, and a cell with
    # a chain of k greater cells ahead of it is at most n - k.
    lo = [1] * (n * n)
    hi = [n] * (n * n)
    for _ in range(n * n):
        changed = False
        for a, outs in enumerate(less):
            for b in outs:
                if lo[b] < lo[a] + 1:
                    lo[b] = lo[a] + 1
                    changed = True
                if hi[a] > hi[b] - 1:
                    hi[a] = hi[b] - 1
                    changed = True
        if not changed:
            break

    cells = [grid[r][c] for r in range(n) for c in range(n)]
    row_mask = [0] * n
    col_mask = [0] * n
    for i, v in enumerate(cells):
        if v:
            row_mask[i // n] |= 1 << v
            col_mask[i % n] |= 1 << v
    full = (1 << (n + 1)) - 2  # bits 1..n
    bound_mask = [(1 << (hi[i] + 1)) - (1 << lo[i]) for i in range(n * n)]

    def candidates(i):
        mask = full & ~row_mask[i // n] & ~col_mask[i % n] & bound_mask[i]
        for b in less[i]:  # cells[i] < cells[b]
            if cells[b]:
                mask &= (1 << cells[b]) - 2  # values below cells[b]
        for a in greater[i]:  # cells[a] < cells[i]
            if cells[a]:
                mask &= full ^ ((1 << (cells[a] + 1)) - 2)
        return mask

    def search(empty):
        if empty == 0:
            return True
        # Most-constrained empty cell first keeps the tree tiny.
        best, best_mask, best_count = -1, 0, n + 1
        for i in range(n * n):
            if cells[i] == 0:
                mask = candidates(i)
                count = bin(mask).count("1")
                if count == 0:
                    return False
                if count < best_count:
                    best, best_mask, best_count = i, mask, count
                    if count == 1:
                        break
        r, c = divmod(best, n)
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask ^= bit
            v = bit.bit_length() - 1
            cells[best] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(empty - 1):
                return True
            cells[best] = 0
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
        return False

    search(cells.count(0))
    return [cells[r * n:(r + 1) * n] for r in range(n)]


def run_batch(text):
    nums = iter(text.split())
    try:
        t = int(next(nums))
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n = int(next(nums))
        k = int(next(nums))
        grid = [[int(next(nums)) for _ in range(n)] for _ in range(n)]
        less = [[] for _ in range(n * n)]
        for _ in range(k):
            r1, c1, r2, c2 = (int(next(nums)) for _ in range(4))
            less[r1 * n + c1].append(r2 * n + c2)
        solved = solve_one(n, grid, less)
        out.extend(" ".join(map(str, row)) for row in solved)
    return "\n".join(out) + ("\n" if out else "")


def main():
    input_dir, output_dir = "/input", "/output"
    files = []
    if os.path.isdir(input_dir):
        files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    if files:
        os.makedirs(output_dir, exist_ok=True)
        for name in files:
            with open(os.path.join(input_dir, name)) as fh:
                result = run_batch(fh.read())
            with open(os.path.join(output_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(run_batch(sys.stdin.read()))


if __name__ == "__main__":
    main()
