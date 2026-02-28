# CLI Calculator

A simple command-line calculator supporting addition, subtraction, multiplication, and division.

## Requirements

- Python 3.6+

## Usage

```bash
python calculator.py <number> <operator> <number>
```

**Operators:** `+` `-` `*` `/` (or `x` for multiply)

### Examples

```bash
python calculator.py 10 + 5      # 15
python calculator.py 20 - 7      # 13
python calculator.py 6 * 4       # 24
python calculator.py 15 / 3      # 5
python calculator.py 7 / 2       # 3.5
```

Division by zero prints an error and exits with code 1.

---

## Web version (CLI themed)

Open `index.html` in a browser for a terminal-style calculator.

- Same usage: type `<number> <operator> <number>` and press Enter (e.g. `10 + 5`).
- Operators: `+` `-` `*` `/` or `x`.
- Output and errors match the CLI; history stays in the “terminal” window.
