"""Minimum Spanning Tree Blitz: exact MST total weight, fastest possible Kruskal.

Reads one graph from /input/<id>.in and writes the answer to /output/<id>.out.
The graph is parsed in C (bytes.split) and each edge is packed into one integer
so that sorting integers sorts by weight, then by nothing that matters.
"""

import os
import sys

MASK = (1 << 17) - 1


def answer(n, m, toks):
    need = n - 1
    if need <= 0:
        return 0
    if m < need:
        return -1

    # One packed integer per edge: weight first, then the endpoints. Sorting
    # integers then sorts by weight, which is all Kruskal needs.
    it = iter(toks)
    next(it)
    next(it)
    keys = [(int(w) << 34) | (int(u) << 17) | int(v) for u, v, w in zip(it, it, it)]
    keys.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    count = 0
    mask = MASK
    for k in keys:
        a = k & mask
        b = (k >> 17) & mask
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
            total += k >> 34
            count += 1
            if count == need:
                return total
    return -1


def main():
    if len(sys.argv) > 1:
        src = sys.argv[1]
        name = os.path.basename(src)
        dst = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        name = os.listdir("/input")[0]
        src = "/input/" + name
        dst = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name

    data = open(src, "rb").read()
    toks = data.split()
    n = int(toks[0])
    m = int(toks[1])

    value = answer(n, m, toks)

    if dst is None:
        os.makedirs("/output", exist_ok=True)
    with open(dst, "wb") as f:
        f.write(b"-1\n" if value == -1 else str(value).encode() + b"\n")


main()
