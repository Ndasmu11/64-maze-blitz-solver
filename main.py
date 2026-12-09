"""64-Maze Blitz: shortest path from S to E in each maze, batched.

Reads /input/<id>.in, writes /output/<id>.out (falls back to stdin/stdout so
the sample check in the brief passes too).
"""
import os
import sys

# '#' is a wall (1); every other cell is open (0). Padding is all wall.
WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def bfs(grid, rows, cols):
    w = cols + 2
    vis = bytearray(b"\x01") * ((rows + 2) * w)  # walls and out-of-grid are 1
    for r in range(rows):
        base = (r + 1) * w + 1
        vis[base:base + cols] = grid[r * cols:(r + 1) * cols].translate(WALL_TABLE)

    p = grid.find(b"S")
    s = (p // cols + 1) * w + p % cols + 1
    p = grid.find(b"E")
    e = (p // cols + 1) * w + p % cols + 1
    if s == e:
        return 0

    vis[s] = 1
    q = [s]
    head = 0
    layer_end = 1
    d = 0
    while head < len(q):
        if head == layer_end:
            d += 1
            layer_end = len(q)
        p = q[head]
        head += 1
        nd = d + 1
        for nb in (p - 1, p + 1, p - w, p + w):
            if not vis[nb]:
                if nb == e:
                    return nd
                vis[nb] = 1
                q.append(nb)
    return -1


def solve(data):
    tok = data.split()
    t = int(tok[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(tok[i])
        c = int(tok[i + 1])
        i += 2
        grid = b"".join(tok[i:i + r])
        i += r
        out.append(str(bfs(grid, r, c)))
    return ("\n".join(out) + "\n").encode()


def main():
    data = sys.stdin.buffer.read()
    if data:
        # sample check path: the batch piped in, answers printed
        sys.stdout.buffer.write(solve(data))
        return
    # grading path: stdin is closed, one test mounted at /input/<id>.in
    name = sorted(n for n in os.listdir("/input") if n.endswith(".in"))[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
