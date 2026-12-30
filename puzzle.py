from pathlib import Path

def box_size(n):
    if n == 4: return 2
    if n == 9: return 3
    raise ValueError("Only 4x4 and 9x9 Sudoku are supported.")

def load_puzzle(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        parts = line.replace(",", " ").split()
        rows.append([int(x) for x in parts])
    n = len(rows)
    box_size(n)
    if len(rows) != n or any(len(r) != n for r in rows):
        raise ValueError("Puzzle must be a square 4x4 or 9x9 grid.")
    if any(v < 0 or v > n for r in rows for v in r):
        raise ValueError(f"Values must be between 0 and {n}; 0 means empty.")
    return rows

def format_grid(grid):
    n = len(grid); b = box_size(n); out=[]
    for i,row in enumerate(grid):
        if i and i % b == 0: out.append("-" * (2*n + b - 1))
        chunks=[]
        for j,v in enumerate(row):
            if j and j % b == 0: chunks.append("|")
            chunks.append(str(v) if v else ".")
        out.append(" ".join(chunks))
    return "\n".join(out)

def peers(grid, r, c):
    n=len(grid); b=box_size(n)
    cells={(r,j) for j in range(n)} | {(i,c) for i in range(n)}
    br=(r//b)*b; bc=(c//b)*b
    cells |= {(i,j) for i in range(br,br+b) for j in range(bc,bc+b)}
    cells.discard((r,c))
    return cells
