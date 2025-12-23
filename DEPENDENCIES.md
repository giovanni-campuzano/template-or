# Dependencies and installation notes

This project requires the following Python packages to run the algorithms in `main.py` and the MILP helper in `milp/milp.py`:

- `pytest` — test runner used by the CI and smoke tests.
- `numpy` — common numeric utilities (used by heuristics).
- `gurobipy` — Gurobi Python bindings (used by `milp/milp.py`).

Installation

1. Create and activate a virtual environment (example on Windows):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

2. Gurobi notes:

- `gurobipy` usually requires installing the Gurobi Optimizer from
  https://www.gurobi.com/downloads/ and configuring a valid license.
- After installing Gurobi, you can often install the Python bindings via
  `pip install gurobipy` or by using the wheel provided by the Gurobi
  installer. See Gurobi documentation for platform-specific steps.
- If you cannot use Gurobi, guard calls to `milp.solve_with_gurobi` with
  `milp.has_gurobi()` to avoid ImportError.

If you want, I can add an alternative `requirements-gurobi.txt` or
instructions to detect and skip Gurobi-dependent tests in CI.
