# Automate testing with GitHub Actions

## Task (from roadmap)
Create a simple Python script with unit tests and set up a GitHub Actions workflow to run those tests on push.

## Starter (not finished)
This template ships **failing tests** and a **workflow skeleton**. You must implement the code and complete the workflow before CI passes.

## Your work
1. **`app.py`** — Implement `add(a: int, b: int) -> int` so it returns the sum of two integers.
2. **`tests/test_app.py`** — Already defines expected behavior; do not change tests unless your instructor says so.
3. **`.github/workflows/ci.yml`** — Replace the placeholder job with real steps:
   - `actions/checkout`
   - `actions/setup-python` (3.11+)
   - `pip install -r requirements-dev.txt`
   - `pytest`

## Verify locally
```bash
pip install -r requirements-dev.txt
pytest -q
```

Push to your fork and confirm the Actions tab shows a green run on `main` or your PR.
