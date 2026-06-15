# Torus Binary Puzzle (TBP)

This repository contains the mathematical exploration and algorithmic solvers for a variant of the Binary Puzzle, referred to as the **Torus Binary Puzzle (TBP)**. This was originally developed as a high school research project.

## 🧩 What is a Torus Binary Puzzle?

A standard Binary Puzzle (also known as Takuzu) is an NP-Complete logic puzzle where a grid must be filled with 1s and 0s according to three rules:
1. No more than two identical numbers can sit next to or below each other.
2. Each row and each column must contain an equal number of 1s and 0s.
3. No two rows and no two columns can be identical.

The **Torus constraint** adds a spatial twist: the board is treated as a continuous loop. The ends of the left and right edges connect, as do the top and bottom edges, forming a 3D torus structure. This means the rules regarding consecutive numbers and unique sequences must hold true across the "seams" of the board. 

## 📂 Repository Structure

* **/docs**: Contains the formal preprint paper detailing the rules, enumeration methods using Fibonacci numbers and Möbius inversion, and the SAT formulations proving the TBP retains NP-Completeness.
* **/src**: The core, functional codebase.
    * `tbp_solver.py`: The primary algorithm utilizing preemptive sets, constraints, and backtracking logic to solve given TBP grids.
    * `tbp_validator.py`: A script to input a grid and verify if it satisfies all Torus Binary Puzzle conditions.
* **/experimental**: Scratchpads and incomplete scripts testing specific mathematical concepts.
    * `bracelet_generator.py`: Work-in-progress code aimed at generating valid TBP rows (bracelets) and Torus combinations invariant to cyclic shifts.
    * `missing_element_permutations.py` & `itertools_sandbox.py`: Sandbox files for testing combinatorial logic and array permutations.
* **/archive**: Older iterations of solvers kept for reference.

## 🚧 Current Status & Future Work

This project is currently a **Work in Progress (WIP)**. The mathematical framework is established, but several programmatic elements are slated for future development:

* **Complete Bracelet Generation:** Finish the `bracelet_generator.py` script to fully automate the generation and filtering of valid TBP cyclic vectors.
* **Optimize Backtracking:** Refine the backtracking algorithm within the main solver to handle larger grid dimensions more efficiently.
* **Automated Testing:** Implement unit tests for the grid validator to ensure edge cases on the toroidal seams are perfectly caught.
