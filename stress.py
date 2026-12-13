"""Build test graphs shaped like the hidden tests, check the entry against a
reference Kruskal, and time it.

Run: python stress.py
"""

import os
import random
import subprocess
import sys
import time

ENTRY = os.path.expanduser("~/makefun-work/entry-mst/main.py")
OUT = os.path.expanduser("~/makefun-work/entry-mst/build")
BIG = (1 << 62) - 1


def write_case(name, n, edges):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".in")
    with open(p, "w", newline="\n") as f:
        f.write(f"{n} {len(edges)}\n")
        f.writelines(f"{u} {v} {w}\n" for u, v, w in edges)
    return p


def reference(n, edges):
    """Plain Kruskal with tuples and union by size: the trusted answer."""
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    for w, u, v in sorted((w, u, v) for u, v, w in edges):
        a, b = find(u), find(v)
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
            total += w
            used += 1
    return total if used == n - 1 else -1


def tree_plus(n, extra, rng, weight):
    """A random spanning tree plus extra edges."""
    edges = []
    for v in range(1, n):
        edges.append((v, rng.randrange(v), weight()))
    for _ in range(extra):
        u = rng.randrange(n)
        v = rng.randrange(n)
        edges.append((u, v, weight()))
    return edges


def make_dense(rng):
    n = 390
    edges = [(u, v, rng.randrange(0, BIG + 1)) for u in range(n) for v in range(u + 1, n)]
    for _ in range(2000):
        u = rng.randrange(n)
        v = rng.randrange(n)
        edges.append((u, v, rng.choice([0, BIG, rng.randrange(BIG + 1)])))
    for _ in range(10):
        v = rng.randrange(n)
        edges.append((v, v, rng.randrange(BIG + 1)))
    return n, edges


def make_repeats(rng):
    return 27720, tree_plus(27720, 87120 - 27719, rng, lambda: rng.choice((1, 2, 3)))


def make_chain(rng):
    n = 49800
    order = list(range(n))
    rng.shuffle(order)
    edges = []
    for i in range(n - 1):
        edges.append((order[i], order[i + 1], i + 1))
    for _ in range(9201):
        u = rng.randrange(n)
        v = rng.randrange(n)
        edges.append((u, v, rng.randrange(BIG + 1)))
    return n, edges


def make_star(rng):
    n = 39600
    edges = [(0, v, rng.randrange(BIG + 1)) for v in range(1, n)]
    for _ in range(18480):
        u = rng.randrange(1, n)
        v = rng.randrange(1, n)
        edges.append((u, v, rng.randrange(BIG + 1)))
    return n, edges


def make_lonely(rng):
    n = 21120
    edges = tree_plus(n - 1, 60720 - (n - 2), rng, lambda: rng.randrange(BIG + 1))
    return n, edges


def make_loops(rng):
    n = 17160
    lo = 1 << 53
    edges = []
    for v in range(1, n):
        w = rng.randrange(lo, lo * 2)
        for _ in range(rng.randrange(1, 5)):
            edges.append((v, rng.randrange(v), w))
    for _ in range(3960):
        v = rng.randrange(n)
        edges.append((v, v, rng.randrange(0, 1001)))
    return n, edges


def make_giants(rng):
    n = 21120
    edges = []
    for v in range(1, n):
        w = 0 if rng.random() < 0.7 else BIG - rng.randrange(0, 3)
        edges.append((v, rng.randrange(v), w))
    while len(edges) < 60720:
        u = rng.randrange(n)
        v = rng.randrange(n)
        edges.append((u, v, rng.choice([BIG, rng.randrange(BIG + 1)])))
    return n, edges


def make_split(rng):
    n = 49800
    half = n // 2
    edges = []
    for v in range(1, half):
        edges.append((v, rng.randrange(v), rng.randrange(1, BIG + 1)))
    for v in range(half + 1, n):
        edges.append((v, rng.randrange(half + 1, v) if v > half + 1 else half, rng.randrange(1, BIG + 1)))
    while len(edges) < 59000:
        u = rng.randrange(n)
        v = rng.randrange(n)
        if (u < half) == (v < half):
            edges.append((u, v, rng.randrange(1, BIG + 1)))
    return n, edges


CASES = [
    ("dense", make_dense),
    ("repeats", make_repeats),
    ("chain", make_chain),
    ("star", make_star),
    ("lonely", make_lonely),
    ("loops", make_loops),
    ("giants", make_giants),
    ("split", make_split),
]


def main():
    rng = random.Random(20261213)
    bad = 0
    for name, maker in CASES:
        n, edges = maker(rng)
        path = write_case(name, n, edges)
        want = reference(n, edges)
        size = os.path.getsize(path) / 1e6
        t0 = time.perf_counter()
        dst = os.path.join(OUT, name + ".out")
        r = subprocess.run([sys.executable, ENTRY, path, dst], capture_output=True, text=True)
        wall = time.perf_counter() - t0
        got = open(dst).read().strip() if r.returncode == 0 else "crash " + r.stderr.replace("\n", " ")
        if r.returncode != 0:
            print(r.stderr[-600:])
        ok = got == str(want)
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {name:<8} n={n:<6} m={len(edges):<6} {size:5.1f}MB wall={wall*1000:6.0f}ms want={str(want)[:24]} got={got[:24]}")
    print("ALL PASS" if not bad else f"{bad} FAILURES")
    return 1 if bad else 0


sys.exit(main())
