# Contributing

Thanks for considering contributing to this template. Minimal steps:

1. Fork the repository and create a feature branch.
2. Run the smoke test locally:

```bash
python -m pip install -r requirements.txt
python -c "import data.utility; print('import ok')"
pytest -q
```

3. Open a pull request describing your change.

Keep changes focused and avoid large refactors in this template repository.
