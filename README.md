# Minimum Vertex Cover Solver

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/yongkangz531-hash/min-vertex-cover-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/yongkangz531-hash/min-vertex-cover-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

A make.fun bounty entry: exact minimum vertex cover size for batches of undirected graphs (n <= 40) in pure Python, standard library only. Minimum vertex cover = n - maximum independent set = n - maximum clique of the complement graph, solved with Tomita-style MCQ branch and bound over int bitmasks (greedy colouring bound, greedy independent set seed). Reads the batch from the only file in /input and writes one integer per graph to /output. Verified on all kit examples and against brute force on small random graphs.
