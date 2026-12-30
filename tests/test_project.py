from pathlib import Path
from puzzle import load_puzzle
from solver import solve_csp
from search import solve_search
from validation import validate_grid

ROOT=Path(__file__).resolve().parents[1]

def test_csp_solves_4x4():
    result=solve_csp(load_puzzle(ROOT/"data/easy4.txt"))
    assert result.solved
    assert validate_grid(result.grid).valid
    assert all(0 not in row for row in result.grid)

def test_csp_solves_9x9():
    result=solve_csp(load_puzzle(ROOT/"data/easy9.txt"))
    assert result.solved
    assert validate_grid(result.grid).valid

def test_csp_callback_records_assignment_steps():
    steps=[]
    result=solve_csp(load_puzzle(ROOT/"data/easy4.txt"), callback=lambda *args: steps.append(args))
    assert result.solved
    assert steps
    assert any(step[-1]=="assign" for step in steps)

def test_invalid_puzzle_rejected():
    assert not validate_grid(load_puzzle(ROOT/"data/invalid4.txt")).valid

def test_search_algorithms_solve_4x4():
    puzzle=load_puzzle(ROOT/"data/easy4.txt")
    for algorithm in ("dfs","bfs","astar"):
        result=solve_search(puzzle,algorithm)
        assert result.solved
        assert validate_grid(result.grid).valid

def test_search_algorithms_solve_9x9():
    puzzle=load_puzzle(ROOT/"data/easy9.txt")
    for algorithm in ("dfs","bfs","astar"):
        result=solve_search(puzzle,algorithm,max_nodes=500000)
        assert result.solved
        assert validate_grid(result.grid).valid
