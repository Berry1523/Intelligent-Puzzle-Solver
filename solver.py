from dataclasses import dataclass
from time import perf_counter
from puzzle import box_size, peers
from validation import validate_grid

@dataclass
class SolveResult:
    solved: bool
    grid: list
    nodes: int
    elapsed: float

def solve_csp(grid, callback=None):
    start=perf_counter(); work=[row[:] for row in grid]; n=len(work)
    def trace(r=None,c=None,value=None,action=""):
        if callback:
            callback([row[:] for row in work],r,c,value,action)
    if not validate_grid(work).valid:
        return SolveResult(False, work, 0, perf_counter()-start)
    nodes=0
    def domain(r,c):
        used={work[i][c] for i in range(n)} | set(work[r])
        b=box_size(n); br=(r//b)*b; bc=(c//b)*b
        used |= {work[i][j] for i in range(br,br+b) for j in range(bc,bc+b)}
        return [v for v in range(1,n+1) if v not in used]
    def choose():
        candidates=[]
        for r in range(n):
            for c in range(n):
                if work[r][c]==0:
                    d=domain(r,c)
                    candidates.append((len(d),r,c,d))
        return min(candidates, default=None, key=lambda x:x[0])
    def backtrack():
        nonlocal nodes
        pick=choose()
        if pick is None: return True
        _,r,c,values=pick
        if not values: return False
        for v in values:
            nodes+=1; work[r][c]=v
            trace(r,c,v,"assign")
            # Forward checking: reject immediately if any remaining cell has no legal value.
            if all(domain(i,j) for i in range(n) for j in range(n) if work[i][j]==0):
                if backtrack(): return True
            work[r][c]=0
            trace(r,c,v,"remove")
        return False
    solved=backtrack()
    return SolveResult(solved, work if solved else [row[:] for row in grid], nodes, perf_counter()-start)
