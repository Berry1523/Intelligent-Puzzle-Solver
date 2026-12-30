# DECISIONS.md — Technical decisions

1. **Python standard library:** selected to keep setup reproducible and avoid dependency failures.
2. **CSP as the primary 9×9 solver:** Sudoku naturally maps to variables (empty cells), domains (digits), and constraints (row, column, box uniqueness).
3. **MRV:** select the unfilled cell with the fewest legal values to reduce branching.
4. **Forward checking:** after each assignment, ensure no remaining cell has an empty domain.
5. **DFS/BFS/A* support:** implemented for 4×4 and 9×9, with a node limit because uninformed search can grow rapidly on 9×9.
6. **CLI first:** a CLI is sufficient under the brief; a graphical frontend is optional.

Alternatives considered: brute-force row-major backtracking (simpler but less informed); external GUI frameworks (extra setup, not needed for core assessment).
