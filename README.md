# C02 — Intelligent Puzzle Solver Suite

A runnable Python project for solving and validating 4×4 and 9×9 Sudoku puzzles.

## Features
- Constraint Satisfaction Problem (CSP) solver using backtracking, Minimum Remaining Values (MRV), and forward checking.
- Uninformed depth-first search (DFS) and breadth-first search (BFS) for 4×4 and 9×9 puzzles.
- Informed A* search for 4×4 and 9×9 puzzles, using the number of empty cells as an admissible heuristic.
- Logic-based puzzle validation (row, column, and box consistency).
- Command-line interface, sample puzzles, automated tests, and benchmark script.

> **Search note:** DFS, BFS, and A* support 4×4 and 9×9 puzzles with a node limit. BFS and A* may use substantial memory on 9×9 Sudoku; CSP remains the recommended choice.

## Requirements
- Python 3.10 or newer
- No third-party packages required for the core application.
- `pytest` is optional and only required to run the test suite.

## Run
From this directory:

```bash
python main.py --help
python main.py solve --file data/easy4.txt --algorithm csp
python main.py solve --file data/easy9.txt --algorithm csp
python main.py solve --file data/easy4.txt --algorithm dfs
python main.py solve --file data/easy4.txt --algorithm bfs
python main.py solve --file data/easy4.txt --algorithm astar
python main.py validate --file data/easy4.txt
python main.py benchmark
python main.py gui --file data/easy4.txt
```

Puzzle format: one row per line, digits separated by spaces; use `0` for an empty cell.
For 4×4 puzzles use digits 1–4 and 2×2 boxes. For 9×9 puzzles use digits 1–9 and 3×3 boxes.

## Algorithm explanation

See [`ALGORITHM_EXPLANATION.md`](ALGORITHM_EXPLANATION.md) for a detailed explanation of states, nodes, frontiers, DFS, BFS, A*, CSP, MRV, forward checking, backtracking, and what the visualizer displays.

## Visualizer

The graphical visualizer displays each assignment and backtrack step, highlights the active cell, and shows the solver activity log.

- Use the **Board** selector to switch between the supplied 4×4 and 9×9 puzzles.
- Choose CSP for 4×4 or 9×9 puzzles.
- DFS, BFS, and A* are available for both 4×4 and 9×9 puzzles.
- Use **Open** to load another puzzle and **Solve & Animate** to run the selected algorithm.

## Course concept mapping
| Course topic | Implementation | Evidence |
|---|---|---|
| Constraint Satisfaction Problems | `solver.py`: domains, MRV, forward checking, backtracking | CSP solver and node counts |
| Uninformed / informed search | `search.py`: DFS, BFS, A* | Search algorithm comparison on 4×4 |
| Logic & knowledge representation | `validation.py`: row/column/box rules and contradiction checks | Validation tests and invalid puzzle example |

## Independent exploration
1. **Minimum Remaining Values + forward checking:** explored as CSP heuristics to reduce the branching factor.
2. **A* search and priority queues:** explored as informed state-space search; the project uses Python's `heapq`.

## Evaluation
Run `python main.py benchmark` to compare CSP, DFS, BFS and A* on the supplied 4×4 puzzle. The output includes solved status, elapsed time, and expanded nodes. Results depend on the computer and Python version. The baseline is plain DFS; CSP and A* are compared against it.

## Repository and submission checklist
- Keep development incremental and create at least 20 meaningful commits from all three team members using their own accounts, as required by the brief. Do not fabricate commit history.
- Add each member's actual responsibilities to `CONTRIBUTING.md`.
- Review and complete `DECISIONS.md`, `AI_USAGE.md`, and `REFLECTION.md` with your team's real development experience.
- Run tests and include actual benchmark output in your final evidence.
- Every member should understand the whole project and be ready for individual viva.

## Limitations
- BFS and A* may require substantial memory on 9×9 puzzles and are subject to a node limit.
- The solver does not guarantee uniqueness; it returns the first solution found.
- No external dataset or trained machine-learning model is used; the project focuses on symbolic AI search and reasoning.
