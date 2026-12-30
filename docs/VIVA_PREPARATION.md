# Viva preparation notes

## 1. What is a CSP?
A Constraint Satisfaction Problem consists of variables, domains, and constraints. In Sudoku, each empty cell is a variable, its possible digits form its domain, and row/column/box uniqueness are constraints.

## 2. What is MRV?
Minimum Remaining Values chooses the unfilled cell with the smallest legal domain. It tries the most constrained variable first.

## 3. What is forward checking?
After assigning a value, forward checking checks the remaining variables. If any variable has no legal value, the assignment is rejected immediately.

## 4. Where is backtracking?
When an assignment leads to a contradiction, the solver resets that cell and tries another candidate.

## 5. Difference between DFS and BFS?
DFS uses a stack (last-in, first-out); BFS uses a queue (first-in, first-out). BFS can require much more memory.

## 6. What is A*?
A* orders states by f(n)=g(n)+h(n), where g is path cost so far and h estimates remaining cost. This project uses the number of empty cells as h for 4×4 puzzles.

## 7. What is the logic component?
The validator checks that no nonzero digit is repeated in a row, column, or sub-grid, and reports contradictions before solving.

## 8. Why restrict BFS/A* to 4×4?
The search space grows rapidly. The restriction keeps the demonstration small and reproducible; CSP is used for 9×9.

## 9. What is the baseline?
Plain DFS is the baseline search method. Compare expanded nodes and elapsed time with the CSP and A* results. Run the benchmark on the same machine and puzzle.

## 10. What should every member know?
Be able to trace one assignment, explain a contradiction, describe each algorithm, run the tests, and explain the team's actual contributions.
