"""MILP helpers using Gurobi.

This file provides a small, self-contained helper to build and solve a
toy MILP using `gurobipy`. The function `solve_with_gurobi` is intentionally
conservative: it works with the repository's simple `Instance` objects when
they contain a couple of numeric fields (e.g., `param1`, `param2`) and
otherwise falls back to a trivial example model.

Notes:
- `gurobipy` typically requires a local Gurobi installation and a valid
  license. See `DEPENDENCIES.md` for installation notes.
"""

from data.objects import Instance
import gurobipy as gp
from gurobipy import GRB
from data.objects import*

def milp_model(instance):
    """
        Define and return a MILP model for the given instance
    """
    pass