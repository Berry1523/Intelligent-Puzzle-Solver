from pathlib import Path
from puzzle import load_puzzle
from solver import solve_csp
from search import solve_search

def run_benchmark():
    puzzle=load_puzzle(Path(__file__).parent/"data"/"easy4.txt")
    print("Benchmark: data/easy4.txt")
    print(f"{'Algorithm':<10} {'Solved':<8} {'Nodes':<10} {'Seconds':<12}")
    for name in ("csp","dfs","bfs","astar"):
        result=solve_csp(puzzle) if name=="csp" else solve_search(puzzle,name)
        print(f"{name:<10} {str(result.solved):<8} {result.nodes:<10} {result.elapsed:<12.6f}")
