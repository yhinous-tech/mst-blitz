# Minimum Spanning Tree Blitz: exact MST weight, fastest Kruskal

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yhinous-tech/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yhinous-tech/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty "Minimum Spanning Tree Blitz: Fastest
Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa),
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`.

`main.py` reads one graph from `/input/<id>.in` and writes the total weight of a
minimum spanning tree to `/output/<id>.out`, or `-1` when the graph is not
connected.

## How it works

1. **Read and split in C.** `open(path, "rb").read().split()` turns the whole
   file into a token list without a Python-level loop over characters.
2. **Pack each edge into one integer.** `key = (w << 34) | (u << 17) | v`.
   Vertices need 17 bits (at most 50,000), so a shift of 17 keeps the three
   fields apart. Packing makes one integer sort by weight first, which is
   exactly the order Kruskal needs, and integer comparison is faster than
   tuple comparison.
3. **Kruskal with union by size and path halving.** Every edge is visited in
   weight order, the two roots are found iteratively (no recursion limit), and
   the loop stops as soon as `n - 1` edges are joined.
4. **Exact integers throughout.** Weights reach 2^62 - 1 and totals pass
   2^63, so nothing is held in a fixed-width integer or a float.

## Checks run

- The 7 public examples and their reference answers: all match.
- 8 generated graphs shaped like the hidden tests (dense 390/77,865; many
  repeated weights 27,720/87,120; a long chain 49,800; a star 39,600; a
  disconnected graph with a lonely vertex; loops and repeated edges with
  weights past 2^53; zeros and giants with an answer past 2^63; two
  components on 49,800 vertices). Each answer matched an independent
  tuple-based Kruskal, and each run took 130-205 ms of wall time against a
  cap of 1.05-1.28 s.

## License

MIT. See `LICENSE`.
