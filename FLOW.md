# FLOW.md — System workflow

```text
Puzzle text file
      |
      v
Load and check grid dimensions / values
      |
      v
Logic validation (row, column, box rules)
      |
      +---- invalid ----> Report contradictions
      |
      v
Select algorithm
  |       |        |
 CSP     DFS/BFS   A*
  |       |        |
  v       v        v
MRV +   State     Priority queue
forward frontier  using f(n)=g(n)+h(n)
checking
  |       |        |
  +-------+--------+
          |
          v
Check complete solution
          |
          v
Display solved grid, expanded nodes and runtime
```

The CSP path uses backtracking with domains and forward checking. Search paths expand one legal cell assignment at a time. The validation module independently checks the final grid.
