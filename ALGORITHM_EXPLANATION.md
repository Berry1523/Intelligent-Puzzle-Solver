# Algorithm and Visualizer Explanation

This document explains what happens when the puzzle solver runs, what the displayed numbers mean, and how each algorithm searches for a solution.

## 1. Core definitions

### State

A **state** is one complete arrangement of the grid at a particular moment.

- `0` means that a cell is empty.
- The original puzzle is the **initial state**.
- For example:

```text
1 . | . 4
. 4 | 1 .
---------
. 1 | 4 .
4 . | . 1
```

is an initial state.

The search implementation converts each grid into a flat tuple, for example:

```text
(1,0,0,4,0,4,1,0,0,1,4,0,4,0,0,1)
```

A tuple makes it easy to store states in lists, queues, sets, and the A* priority queue.

### Node

A **node** usually means one searched state.

- In the search algorithms (`DFS`, `BFS`, and `A*`), a node is a grid currently taken from the frontier.
- **Expanded nodes** means the number of states removed and examined.
- CSP uses a slightly different meaning: in `solver.py`, each attempted assignment is counted as a node.

Do not compare node counts strictly across algorithms. CSP counts assignments, while DFS/BFS/A* count examined grid states.

### Frontier

The **frontier** is the collection of discovered states that may still need to be examined.

- DFS stores it in a stack: examine the newest state first.
- BFS stores it in a queue: examine the oldest state first.
- A* stores it in a priority queue: examine the state with the lowest `f(n)` first.

### Seen states

The `seen` set prevents the search from processing the same grid more than once. This avoids repeated work and can also stop cycles.

### Solution state

A state is solved when no `0` remains. The final grid is independently checked using `validation.py` to confirm that every row, column, and box contains valid unique digits.

## 2. How a move is generated

The search starts at the initial grid and examines empty cells from left to right and then top to bottom.

For the first empty cell, the search tries every digit allowed by Sudoku rules:

1. The digit must not appear in the row.
2. The digit must not appear in the column.
3. The digit must not appear in the 3×3 or 2×2 box.

Each legal digit creates a new state. For example, changing one value from `0` to `2` creates a child state. The search continues from those states until it finds a complete grid or reaches the node limit.

## 3. CSP solver

CSP means **Constraint Satisfaction Problem**. The solver models each empty cell as a variable and the Sudoku rules as constraints.

### Domain

A domain is the list of digits that may legally be placed in one empty cell.

For a selected cell, the solver combines three used-value sets:

- digits in the same row;
- digits in the same column;
- digits in the same box.

It then tries the remaining digits from `1` through `n`, where `n` is 4 or 9.

### MRV

MRV means **Minimum Remaining Values**.

The solver scans every empty cell and chooses the one with the fewest legal digits. This does not make guesses about the answer; it chooses the most constrained cell first. A tie is resolved by normal row-and-column order.

Example:

- A cell with only digit `2` available is chosen before one with values `[1,3,4]`.

### Forward checking

After placing a digit, the solver checks every remaining empty cell and calculates its domain. If any remaining cell has no legal value, that assignment is immediately rejected.

This is more informed than plain DFS because it detects dead ends early.

### Backtracking

Backtracking means undoing the latest assignment and trying the next legal digit.

1. Assign a value.
2. Run forward checking.
3. If a solution is still possible, continue recursively.
4. If not, remove the value and try another choice.

In the visualizer:

- blue-highlighted cells are assignments;
- red-highlighted cells are backtracking removals;
- the activity log identifies the row and column.

## 4. DFS

DFS means **Depth-First Search**.

DFS follows one branch deeply before returning to another branch.

In this implementation:

- the frontier is a Python list used as a stack;
- `frontier.pop()` removes the newest state;
- newly generated states are appended;
- the search generally follows the latest branch first.

Advantages:

- low frontier memory compared with BFS;
- easy to find a solution quickly if the first branch is successful.

Disadvantages:

- it may go deep into a wrong branch;
- the path is not guaranteed to be the shortest;
- for 9×9 puzzles, a poor first sequence can create many dead states.

## 5. BFS

BFS means **Breadth-First Search**.

BFS examines all states at the current depth before checking deeper states.

In this implementation:

- the frontier is a `deque`;
- `frontier.popleft()` removes the oldest state;
- new states are added on the right;
- every grid at depth `d` is considered before any grid at depth `d+1`.

The first complete solution found by BFS has the minimum number of assignments, because every depth is examined in order.

Advantages:

- shortest solution depth in terms of assignments;
- systematic and complete while within the node limit.

Disadvantages:

- it stores all states at the current depth;
- memory use can become very large on 9×9 puzzles.

## 6. A*

A* explores states using a priority score:

```text
f(n) = g(n) + h(n)
```

- `g(n)` is the number of assignments made from the initial state;
- `h(n)` is the number of empty cells in the current state;
- therefore `f(n)` is the estimated total number of assignments from the initial state to completion.

The priority queue stores the state with the smallest `f(n)` first.

The heuristic is admissible for this puzzle because at least one assignment is needed for every remaining empty cell. It never estimates a solution length larger than the real required number of assignments.

A* keeps a `best` cost dictionary. If a state has already been reached with a lower cost, a more expensive route to the same state is not added again.

Advantages:

- usually explores fewer states than BFS by giving promising states priority;
- prefers states that are closer to completion.

Disadvantages:

- the priority queue still needs memory;
- for 9×9 puzzles, the number of possible states can remain very large.

## 7. The node limit

The search implementations use a maximum node count:

- default implementation limit: `500,000` states;
- this prevents the graphical program or terminal from running indefinitely.

If the limit is reached before finding a solved grid, the result is reported as unsolved. A node limit is a safety feature, not part of Sudoku itself.

CSP does not use the search-state node limit. It performs recursive backtracking and forward checking instead.

## 8. What the visualizer shows

The visualizer has:

- a **Board** selector for 4×4 or 9×9;
- an **Algorithm** selector for CSP, DFS, BFS, or A*;
- an **Open** button for a custom puzzle file;
- a grid canvas;
- an activity log;
- a status line containing solved status, expanded nodes, and elapsed time.

For CSP traces, the callback receives each assignment or removal and redraws the grid.

For DFS, BFS, and A*, the callback receives generated states. The animation redraws these states one after another and logs them.

Note that the search solver performs the complete calculation first, and the animation then plays its recorded states. This prevents Tkinter animation timing from changing the solver result.

## 9. 4×4 example comparison

For a 4×4 puzzle:

- CSP: chooses a highly constrained cell and assigns legal values with backtracking.
- DFS: follows one grid branch to its end, returning when it finds a contradiction.
- BFS: checks the grid states level by level.
- A*: prioritizes states with the lowest `g(n) + h(n)` value.

CSP usually explores far fewer assignments because MRV and forward checking reject dead ends early. DFS may be highly dependent on value order. BFS and A* can both be useful demonstrations of search order, even though larger puzzles require more memory.

## 10. 9×9 behavior

In 9×9 Sudoku:

- the initial state has 81 cells;
- each 3×3 box has nine cells;
- each variable has digits 1 through 9;
- the state space is much larger than a 4×4 puzzle;
- plain DFS, BFS, and A* create a grid state for every attempted move.

CSP remains more practical because MRV and forward checking use Sudoku constraints directly rather than exploring every board state uniformly.
