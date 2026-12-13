"""Compare parsing/sorting variants on the stress inputs."""

import os
import time

OUT = os.path.expanduser("~/makefun-work/entry-mst/build")
MASK = (1 << 17) - 1


def load(name):
    return open(os.path.join(OUT, name + ".in"), "rb").read()


def v_current(data):
    toks = data.split()
    n = int(toks[0])
    m = int(toks[1])
    keys = []
    add = keys.append
    int_ = int
    i = 2
    for _ in range(m):
        u = int_(toks[i])
        v = int_(toks[i + 1])
        w = int_(toks[i + 2])
        i += 3
        add((w << 34) | (u << 17) | v)
    keys.sort()
    return keys


def v_comp(data):
    toks = data.split()
    n = int(toks[0])
    m = int(toks[1])
    it = iter(toks)
    next(it)
    next(it)
    keys = [(int(w) << 34) | (int(u) << 17) | int(v) for u, v, w in zip(it, it, it)]
    keys.sort()
    return keys


def v_slice(data):
    toks = data.split()
    m = int(toks[1])
    sub = toks[2:2 + 3 * m]
    a = sub[0::3]
    b = sub[1::3]
    c = sub[2::3]
    keys = [(int(w) << 34) | (int(u) << 17) | int(v) for u, v, w in zip(a, b, c)]
    keys.sort()
    return keys


def v_sorted_no_pack(data):
    toks = data.split()
    m = int(toks[1])
    sub = toks[2:2 + 3 * m]
    a = sub[0::3]
    b = sub[1::3]
    c = sub[2::3]
    return a, b, c


def timeit(fn, data, reps=3):
    best = 1e9
    for _ in range(reps):
        t = time.perf_counter()
        fn(data)
        best = min(best, time.perf_counter() - t)
    return best * 1000


for name in ("dense", "repeats", "chain", "star", "giants"):
    data = load(name)
    print(f"{name:<8} {len(data)/1e6:5.2f}MB  "
          f"current={timeit(v_current, data):6.1f}ms  "
          f"comp={timeit(v_comp, data):6.1f}ms  "
          f"slice={timeit(v_slice, data):6.1f}ms")
