# Contributing

Thanks for helping! Good first contributions:

- **Add skills for your field** to `resume_analyzer/data/skills.txt` (one line per skill,
  aliases separated by `|`). This directly improves matching for everyone.
- **Add design or content rules** in `resume_analyzer/design.py` / `resume_analyzer/analyzer.py`.
- **New resume templates** in `resume_analyzer/render.py` (`TEMPLATES`, HTML + DOCX).
- **Translations / other languages**: section-heading aliases live in `resume_analyzer/structure.py`.

## Dev setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
python run.py          # start the app
python -m pytest -q    # run tests
```

Please add a test in `tests/` for behavior changes, and keep the app fully offline:
no network calls except the optional, user-enabled local Ollama integration.
