# AI Permit Automation

AI-driven permit filing simulation for construction and solar workflows. The project models a production-style automation stack with modular agents, workflow orchestration, deterministic LLM decisions, structured logging, tests, and a browser UI.

## What it does

1. Receives a construction permit request
2. Resolves the correct jurisdiction from the address
3. Uses an LLM client abstraction to determine permit type and required fields
4. Opens a simulated permit portal through a Playwright-compatible automation layer
5. Parses page fields and fills the form dynamically
6. Submits the permit and records the result
7. Writes logs and submission records for review

## Run the workflow

```bash
python main.py
```

## Run the UI

```bash
python main.py --ui
```

Then open `http://127.0.0.1:5000`.

## Run tests

```bash
python -m pytest -q
```

## Notes

- The automation layer supports `chromium`, `firefox`, and `webkit`.
- If Playwright is not installed, the workflow still runs in deterministic simulation mode.
- Submission history is stored in `data/submission_records.json`.
