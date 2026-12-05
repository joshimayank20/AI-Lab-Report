# Artificial Intelligence Laboratory

**Student:** Mayank Joshi  
**USN:** 1WA24CS168  
**Institution:** B.M.S. College of Engineering  
**Department:** Computer Science and Engineering  
**Course:** Artificial Intelligence  
**Course Code:** 23CS5PCAIN  
**Session:** September 2026 - December 2026

GitHub Repository: <https://github.com/joshimayank20/AI-Lab-Report>

## Project Overview

Python implementations of the ten Artificial Intelligence laboratory
experiments (Program 1 has two parts and Program 2 has two search methods),
organised week by week. Every program is a standalone Python 3 script that uses
only the standard library, prints its student details at the end, and has
sample outputs in the matching `outputs/` folder.

## Objectives

- Implement classic game-playing and agent programs (Tic-Tac-Toe, vacuum cleaner agent).
- Solve the 8-puzzle with uninformed (DFS, IDS) and informed (A*) search.
- Apply local search (hill climbing, simulated annealing) to N-Queens.
- Represent knowledge and perform inference in propositional and first order logic.
- Implement unification, forward chaining and resolution.
- Implement adversarial search with alpha-beta pruning.

## Experiment Index

The "Lab report" column is the experiment numbering used in the lab report;
the file numbers follow the repository's week-wise layout.

| Week | Lab report | Experiment | Program | Outputs |
|------|-----------|------------|---------|---------|
| 1 | Program 1(a) | Tic-Tac-Toe Game | [experiment_1_tictactoe.py](week-1/experiment_1_tictactoe.py) | [outputs](week-1/outputs) |
| 1 | Program 1(b) | Vacuum Cleaner Agent | [experiment_2_vacuum_cleaner.py](week-1/experiment_2_vacuum_cleaner.py) | [outputs](week-1/outputs) |
| 2 | Program 2 | 8-Puzzle using DFS and Iterative Deepening Search | [experiment_3_8_puzzle_dfs_ids.py](week-2/experiment_3_8_puzzle_dfs_ids.py) | [outputs](week-2/outputs) |
| 3 | Program 3 | A* Search Algorithm | [experiment_4_astar_search.py](week-3/experiment_4_astar_search.py) | [outputs](week-3/outputs) |
| 4 | Program 4 | Hill Climbing Search for N-Queens | [experiment_5_hill_climbing_n_queens.py](week-4/experiment_5_hill_climbing_n_queens.py) | [outputs](week-4/outputs) |
| 5 | Program 5 | Simulated Annealing for 8-Queens | [experiment_6_simulated_annealing_8_queens.py](week-5/experiment_6_simulated_annealing_8_queens.py) | [outputs](week-5/outputs) |
| 6 | Program 6 | Propositional Logic KB and Truth-Table Entailment | [experiment_7_propositional_logic.py](week-6/experiment_7_propositional_logic.py) | [outputs](week-6/outputs) |
| 7 | Program 7 | Unification in First Order Logic | [experiment_8_unification_fol.py](week-7/experiment_8_unification_fol.py) | [outputs](week-7/outputs) |
| 8 | Program 8 | First Order Logic KB - Forward Reasoning | [experiment_9_forward_chaining.py](week-8/experiment_9_forward_chaining.py) | [outputs](week-8/outputs) |
| 9 | Program 9 | First Order Logic KB - Resolution | [experiment_10_resolution.py](week-9/experiment_10_resolution.py) | [outputs](week-9/outputs) |
| 10 | Program 10 | Alpha-Beta Pruning | [experiment_11_alpha_beta_pruning.py](week-10/experiment_11_alpha_beta_pruning.py) | [outputs](week-10/outputs) |

## Week-wise Navigation

[Week 1](week-1) | [Week 2](week-2) | [Week 3](week-3) | [Week 4](week-4) | [Week 5](week-5) |
[Week 6](week-6) | [Week 7](week-7) | [Week 8](week-8) | [Week 9](week-9) | [Week 10](week-10)

## Technologies Used

- Python 3 (standard library only: `itertools`, `heapq`, `math`, `random`, `re`)
- Git and GitHub

## Python Installation

1. Install Python 3.8 or newer from <https://www.python.org/downloads/>.
2. Check the installation: `python3 --version` (on Windows: `python --version`).
3. No `pip install` step is needed - see [requirements.txt](requirements.txt).

## Clone and Run

```bash
git clone https://github.com/joshimayank20/AI-Lab-Report.git
cd AI-Lab-Report

python3 week-1/experiment_1_tictactoe.py
python3 week-1/experiment_2_vacuum_cleaner.py
python3 week-2/experiment_3_8_puzzle_dfs_ids.py
python3 week-3/experiment_4_astar_search.py
python3 week-4/experiment_5_hill_climbing_n_queens.py
python3 week-5/experiment_6_simulated_annealing_8_queens.py
python3 week-6/experiment_7_propositional_logic.py
python3 week-7/experiment_8_unification_fol.py
python3 week-8/experiment_9_forward_chaining.py
python3 week-9/experiment_10_resolution.py
python3 week-10/experiment_11_alpha_beta_pruning.py
```

## Sample Input / Output

Each program that asks for input shows its default in square brackets; press
Enter to use it.

| Program | Sample input | Sample output file |
|---------|--------------|--------------------|
| Tic-Tac-Toe | menu `2`, then move `5` | [tictactoe_output.txt](week-1/outputs/tictactoe_output.txt) |
| Vacuum cleaner | defaults (A and B dirty, start in A) | [vacuum_cleaner_output.txt](week-1/outputs/vacuum_cleaner_output.txt) |
| 8-Puzzle DFS / IDS | `123046758` to `123456780` | [DFS](week-2/outputs/8_puzzle_dfs_output.txt), [IDS](week-2/outputs/8_puzzle_ids_output.txt), [unsolvable](week-2/outputs/8_puzzle_unsolvable_output.txt) |
| A* | `283164075` to `123804765` | [astar_output.txt](week-3/outputs/astar_output.txt) |
| Hill climbing | none (fixed seed 7) | [hill_climbing_output.txt](week-4/outputs/hill_climbing_output.txt) |
| Simulated annealing | none (fixed seed 3) | [simulated_annealing_output.txt](week-5/outputs/simulated_annealing_output.txt) |
| Propositional logic | `(P => Q) ^ P`, query `Q` | [entailed](week-6/outputs/propositional_logic_output.txt), [not entailed](week-6/outputs/propositional_logic_not_entailed_output.txt) |
| Unification | `Eats(x,Apple)`, `Eats(Riya,y)` | [success](week-7/outputs/unification_output.txt), [failure](week-7/outputs/unification_failure_output.txt), [occurs check](week-7/outputs/unification_occurs_check_output.txt) |
| Forward chaining | none | [forward_chaining_output.txt](week-8/outputs/forward_chaining_output.txt) |
| Resolution | none | [resolution_output.txt](week-9/outputs/resolution_output.txt) |
| Alpha-beta pruning | none | [alpha_beta_output.txt](week-10/outputs/alpha_beta_output.txt) |

**Note:** the `.txt` files in the `outputs/` folders are reproducible sample
outputs, generated by running the programs with the inputs stated at the top of
each file. Terminal screenshots of actual runs belong in the `screenshots/`
folders.

Conventions for the logic programs: in Weeks 7-9, *variables* start with a
lower-case letter and *constants, predicates and functions* start with an
upper-case letter (for example `Eats(x, Apple)`). In Week 6, propositional
symbols start with an upper-case letter and the operators are `~`, `^`, `v`,
`=>` and `<=>`.

## Repository Structure

```
AI-Lab-Report/
├── README.md
├── requirements.txt
├── .gitignore
├── week-1/   experiment_1_tictactoe.py, experiment_2_vacuum_cleaner.py, outputs/, screenshots/
├── week-2/   experiment_3_8_puzzle_dfs_ids.py, outputs/, screenshots/
├── week-3/   experiment_4_astar_search.py, outputs/, screenshots/
├── week-4/   experiment_5_hill_climbing_n_queens.py, outputs/, screenshots/
├── week-5/   experiment_6_simulated_annealing_8_queens.py, outputs/, screenshots/
├── week-6/   experiment_7_propositional_logic.py, outputs/, screenshots/
├── week-7/   experiment_8_unification_fol.py, outputs/, screenshots/
├── week-8/   experiment_9_forward_chaining.py, outputs/, screenshots/
├── week-9/   experiment_10_resolution.py, outputs/, screenshots/
└── week-10/  experiment_11_alpha_beta_pruning.py, outputs/, screenshots/
```

## Author

**Mayank Joshi** (USN 1WA24CS168), Department of Computer Science and
Engineering, B.M.S. College of Engineering, Bengaluru.  
GitHub: [joshimayank20](https://github.com/joshimayank20) -
Repository: <https://github.com/joshimayank20/AI-Lab-Report>
