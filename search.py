from collections import deque
from heapq import heappush, heappop
from time import perf_counter
from dataclasses import dataclass
from puzzle import box_size
from validation import validate_grid

@dataclass
class SearchResult:
    solved: bool
    grid: list
    nodes: int
    elapsed: float

def _valid_move(g,r,c,v):
    n=len(g); b=box_size(n)
    if v in g[r] or any(g[i][c]==v for i in range(n)): return False
    br=(r//b)*b; bc=(c//b)*b
    return all(g[i][j]!=v for i in range(br,br+b) for j in range(bc,bc+b))

def solve_search(grid, algorithm="dfs", max_nodes=500000, callback=None):
    if len(grid) not in (4, 9): raise ValueError("Search demonstrations support 4x4 and 9x9 puzzles.")
    start=perf_counter(); n=len(grid)
    if not validate_grid(grid).valid: return SearchResult(False,grid,0,perf_counter()-start)
    initial=tuple(v for row in grid for v in row)
    def state_grid(state):
        return [list(state[i:i+n]) for i in range(0,n*n,n)]
    def expand(state):
        g=state_grid(state)
        for k,v in enumerate(state):
            if v==0:
                r,c=divmod(k,n)
                for x in range(1,n+1):
                    if _valid_move(g,r,c,x):
                        nxt=list(state); nxt[k]=x
                        yield tuple(nxt)
                break
    def solved(s): return 0 not in s
    def report(s):
        if callback: callback(state_grid(s))
    nodes=0; seen={initial}
    if algorithm=="dfs":
        frontier=[initial]
        while frontier and nodes<max_nodes:
            s=frontier.pop(); nodes+=1
            if solved(s): return SearchResult(True,state_grid(s),nodes,perf_counter()-start)
            for nxt in expand(s):
                if nxt not in seen:
                    seen.add(nxt); frontier.append(nxt); report(nxt)
    elif algorithm=="bfs":
        frontier=deque([initial])
        while frontier and nodes<max_nodes:
            s=frontier.popleft(); nodes+=1
            if solved(s): return SearchResult(True,state_grid(s),nodes,perf_counter()-start)
            for nxt in expand(s):
                if nxt not in seen:
                    seen.add(nxt); frontier.append(nxt); report(nxt)
    elif algorithm=="astar":
        heap=[]; heappush(heap,(initial.count(0),0,initial)); best={initial:0}
        while heap and nodes<max_nodes:
            _,cost,s=heappop(heap); nodes+=1
            if solved(s): return SearchResult(True,state_grid(s),nodes,perf_counter()-start)
            for nxt in expand(s):
                nc=cost+1
                if nc<best.get(nxt,10**9):
                    best[nxt]=nc; heappush(heap,(nc+nxt.count(0),nc,nxt)); report(nxt)
    else: raise ValueError("Algorithm must be dfs, bfs or astar.")
    return SearchResult(False,grid,nodes,perf_counter()-start)
