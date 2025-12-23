# template-or

Template repository for operation-research experiment scripts.

Overview
- `main.py`: intended experiment runner (stub). Implement CLI and orchestration here.
- `data/`: domain dataclasses (`data/objects.py`) and parsers (`data/utility.py`).
- `metaheuristic/`: heuristic algorithm building blocks (algorithm core, neighborhoods, etc.).
- `milp/`: exact-solver models and MILP code.

Quickstart
1. Create a python environment and install dependencies:

```bash
python -m pip install --user virtualenv
python -m virtualenv .venv
.venv\Scripts\activate   # Windows
python -m pip install -r requirements.txt
```

2. Run the minimal smoke test:

```bash
pytest -q
```

3. Run the project (once `main.py` is implemented):

```bash
python main.py
```

Contributing
See `CONTRIBUTING.md` for a short guide.

Notes for template consumers
- To adapt the data model, edit `data/objects.py` and update `data/utility.py` to keep parsers consistent.
- Implement algorithm orchestration in `main.py` and keep heuristics inside `metaheuristic/`.

