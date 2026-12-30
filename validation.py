from dataclasses import dataclass
from puzzle import box_size

@dataclass
class Validation:
    valid: bool
    errors: list

def validate_grid(grid):
    n=len(grid); b=box_size(n); errors=[]
    if any(len(row)!=n for row in grid):
        return Validation(False, ["Grid is not square."])
    for i in range(n):
        for label, values in (
            (f"row {i+1}", grid[i]),
            (f"column {i+1}", [grid[r][i] for r in range(n)])
        ):
            vals=[v for v in values if v]
            if any(v<1 or v>n for v in vals) or len(vals)!=len(set(vals)):
                errors.append(f"Duplicate or out-of-range value in {label}.")
    for br in range(0,n,b):
        for bc in range(0,n,b):
            vals=[grid[r][c] for r in range(br,br+b) for c in range(bc,bc+b) if grid[r][c]]
            if len(vals)!=len(set(vals)):
                errors.append(f"Duplicate value in box starting at row {br+1}, column {bc+1}.")
    return Validation(not errors, errors)
