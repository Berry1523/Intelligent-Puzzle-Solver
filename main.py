import argparse
from pathlib import Path
from puzzle import load_puzzle, format_grid
from solver import solve_csp
from search import solve_search
from validation import validate_grid
from benchmark import run_benchmark

def main():
    parser = argparse.ArgumentParser(description="Intelligent Puzzle Solver Suite")
    sub = parser.add_subparsers(dest="command", required=True)
    solve_p = sub.add_parser("solve", help="Solve a Sudoku puzzle")
    solve_p.add_argument("--file", required=True)
    solve_p.add_argument("--algorithm", choices=["csp", "dfs", "bfs", "astar"], default="csp")
    val_p = sub.add_parser("validate", help="Validate a puzzle")
    val_p.add_argument("--file", required=True)
    sub.add_parser("benchmark", help="Compare algorithms on the sample 4x4 puzzle")
    gui_p = sub.add_parser("gui", help="Open the animated graphical puzzle visualizer")
    gui_p.add_argument("--file", default="data/easy4.txt")
    args = parser.parse_args()

    if args.command == "gui":
        from visualization import PuzzleVisualizer
        app = PuzzleVisualizer(args.file)
        app.mainloop()
        return

    if args.command == "benchmark":
        run_benchmark()
        return
    grid = load_puzzle(args.file)
    if args.command == "validate":
        result = validate_grid(grid)
        print("Valid so far." if result.valid else "Invalid: " + "; ".join(result.errors))
        return
    print("Input:")
    print(format_grid(grid))
    if args.algorithm == "csp":
        result = solve_csp(grid)
    else:
        result = solve_search(grid, args.algorithm)
    print(f"\nAlgorithm: {args.algorithm}")
    print(f"Solved: {result.solved} | Expanded nodes: {result.nodes} | Time: {result.elapsed:.6f}s")
    if result.solved:
        print(format_grid(result.grid))
    else:
        print("No solution found (or search limit reached).")

if __name__ == "__main__":
    main()
