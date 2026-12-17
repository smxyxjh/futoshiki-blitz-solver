# Futoshiki Blitz: Fastest Inequality Grid Solver

[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/smxyxjh/futoshiki-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/smxyxjh/futoshiki-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Original entry for the make.fun bounty above.

## Run

```bash
python3 main.py
```

Reads each batch in `/input/<id>.in` and writes the solved grids to
`/output/<id>.out`. With no input files it reads a batch from stdin
and prints the solution, matching the public sample. The solver uses
inequality-chain bounds, row/column bitmasks and most-constrained-cell
backtracking.
