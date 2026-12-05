# Project memory

## Product intent & audience

- Python CLI app: "Interactive Calculator & Unit Converter" — arithmetic, distance/temperature conversion, currency conversion (INR, USD, EUR).
- Audience: a Python beginner learning how functions, conditionals, loops, and input handling work together; code must stay readable with docstrings, comments, and brief explanatory notes.

## Brand personality & voice

- Friendly, educational, encouraging tone in program output and explanations.
- Error messages are gentle ("try again"), never technical stack traces.

## Visual design & UX direction

- Plain-text terminal UI; numbered main menu (1–5) with exit option.
- Prompt-driven flows: each feature asks for inputs step by step, re-prompting on invalid entries.
- Clarity over decoration — no colors/complex formatting implied.
- Browser preview: recreated terminal window (dark theme, window chrome with dots) running the CLI via Pyodide; prompts surfaced as small input popups; status badge ("Loading Python" → "Ready" → "Running") and a RUN AGAIN button to restart the session.

## Decisions, constraints & rationale

- Single standalone script (`calculator.py`); no database or external dependencies.
- Currency rates are predefined constants at the top of the file, clearly listed and user-editable, so the CLI works offline/reliably.
- Input validation via `while True` loops plus `try/except`; division by zero handled with a friendly message.
- Menu routing with `if/elif/else`; each feature in its own function; main loop exits only on the exit choice.
- Verified with sample test inputs; runs via `python3 calculator.py`.
- Preview uses a Pyodide-based HTML page with the `calculator.py` source embedded as a snapshot; must be refreshed whenever the Python code changes. Requires internet on first load.

## Open questions & assumptions

- Exchange rates are static; assumed the user will update them manually (no live API).
- Assumed conversion factors (km↔miles, °C↔°F) are standard and fixed.
- No persistence/history of calculations assumed or requested.
- Preview snapshot may drift from `calculator.py` if edits aren't synced — keep in mind on future code changes.