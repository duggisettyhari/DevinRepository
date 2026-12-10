# Calculator App

A simple calculator app built with Python and Tkinter.

Implements [issue #1](https://github.com/duggisettyhari/DevinRepository/issues/1).

## Features

- Basic arithmetic: `+`, `-`, `*`, `/`, `%`
- Parentheses, decimals, and negative numbers
- Mouse (buttons) and keyboard input; `Enter` = equals, `Backspace` = delete, `Esc` = clear
- Expressions evaluated via a safe AST-based parser (no `eval`) in `calculator.py`

## Requirements

- Python 3.10+
- Tkinter — on Debian/Ubuntu: `sudo apt install python3-tk`
  (bundled with Python on Windows/macOS)

## Run

```bash
python3 app.py
```

## Test

The core logic is pure Python and testable without a display:

```bash
python3 -m unittest test_calculator -v
```

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Tkinter GUI |
| `calculator.py` | Safe arithmetic expression evaluator |
| `test_calculator.py` | Unit tests for the evaluator |
