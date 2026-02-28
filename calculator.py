#!/usr/bin/env python3
"""CLI calculator supporting addition, subtraction, multiplication, and division."""

import sys


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "x": multiply,
    "/": divide,
}


def parse_number(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        raise ValueError(f"Invalid number: {s}")


def main() -> None:
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <number> <operator> <number>")
        print("  Operators: + - * / (or x for multiply)")
        print("  Example:   python calculator.py 10 + 5")
        sys.exit(1)

    _, left_str, op, right_str = sys.argv

    if op not in OPS:
        print(f"Unknown operator: {op}. Use one of: + - * / x")
        sys.exit(1)

    try:
        left = parse_number(left_str)
        right = parse_number(right_str)
    except ValueError as e:
        print(e)
        sys.exit(1)

    try:
        result = OPS[op](left, right)
    except ValueError as e:
        print(e)
        sys.exit(1)

    # Show integers without decimal when appropriate
    out = int(result) if result == int(result) else result
    print(out)


if __name__ == "__main__":
    main()
