# Torus Binary Puzzle (`torus_bp`)

Algorithmic solvers, puzzle generators, and mathematical exploration for the **Torus Binary Puzzle**—a toroidal variant of the NP-complete Binary Puzzle (Takuzu/Binairo) where grid boundaries wrap around modulo $N$.

---

## Overview

In a standard $N \times N$ Binary Puzzle, players fill a grid with `0`s and `1`s subject to local adjacency, balance, and uniqueness constraints. In the **toroidal variant**, the top edge connects seamlessly to the bottom edge and the left edge connects to the right edge ($T^2 = S^1 \times S^1$).

This repository explores how periodic boundary conditions alter the puzzle's combinatorial structure, constrain valid row/column configurations to cyclic binary bracelets, and affect the performance of exact solving algorithms.

### Puzzle Rules ($N \times N$, where $N$ is even)
1. **Equal Balance:** Every row and every column must contain exactly $N/2$ zeros and $N/2$ ones.
2. **Toroidal No-Three-Consecutive:** No three adjacent cells in any row or column may contain the same digit, **including across wrap-around boundaries** (e.g., indices `[N-2, N-1, 0]` and `[N-1, 0, 1]`).
3. **Line Uniqueness:** No two rows may be identical, and no two columns may be identical.

---

## Features

- **Constraint-Propagation & Backtracking Solver:** Combines deterministic toroidal deduction rules (wrap-around pair/sandwich avoidance, line completion, and duplicate-line prevention) with recursive depth-first search and Minimum Remaining Values (MRV) branching.
- **Unique-Solution Puzzle Generator:** Generates valid toroidal boards and iteratively removes clues while verifying solution uniqueness.
- **Combinatorial & Mathematical Analysis:** Tools for enumerating valid cyclic rows and full toroidal grids for small $N$, analyzing symmetry classes under dihedral/translational group actions, and studying growth rates.
- **Validation & Edge-Case Testing:** Built-in board verification checking wrap-around triples, balance counts, and row/column uniqueness.

---

## Repository Structure

```text
torus_bp/
├── src/                  # Core solver, validator, and puzzle generator modules
├── notebooks/            # Mathematical exploration and enumeration scripts
├── tests/                # Unit tests for wrap-around boundary logic and solvers
├── requirements.txt      # Python dependencies
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+

### Installation
```bash
git clone [https://github.com/mihirvc19/torus_bp.git](https://github.com/mihirvc19/torus_bp.git)
cd torus_bp
pip install -r requirements.txt
```

### Quick Usage
```python
from torus_bp.solver import TorusSolver
from torus_bp.board import Board

# 0 = zero, 1 = one, None = empty cell (4x4 example)
initial_grid = [
    [1,    None, None, 0   ],
    [None, 0,    None, None],
    [None, None, 1,    None],
    [0,    None, None, None],
]

board = Board(initial_grid)
solver = TorusSolver(board)

if solver.solve():
    print(solver.board)
else:
    print("No valid toroidal solution exists.")
```

---

## Mathematical Notes

- **Cyclic Line Space:** Unlike planar Binary Puzzles where valid rows of length $N$ are linear strings avoiding `000` and `111`, valid toroidal rows correspond to balanced binary necklaces/bracelets avoiding `000` and `111` cyclically. This significantly reduces the candidate state space per line—especially for small $N$ (e.g., for $N=4$, only $\binom{4}{2} = 6$ balanced rows exist, all of which remain valid cyclically, whereas for $N=6$, cyclic constraints eliminate several otherwise valid planar rows).
- **Complexity:** Like the standard planar Binary Puzzle, solving an arbitrary $N \times N$ Torus Binary Puzzle is **NP-complete**.

---

## Roadmap

- [ ] Add SAT/SMT (`PySAT` / `Z3`) and Algorithm X (Dancing Links) solver backends for benchmarking.
- [ ] Publish runtime and node-expansion benchmarks across grid sizes ($4 \times 4$ through $14 \times 14$).
- [ ] Build an interactive client-side web visualizer with a toggleable ghost wrap-around overlay.

---

## License

This project is open-source and available under the [MIT License](LICENSE).
