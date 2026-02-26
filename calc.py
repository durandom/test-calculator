#!/usr/bin/env python3
# calc.py — Simple integer calculator.
# Usage: calc.py <num1> <op> <num2>
# Supported operators: + - x / %

import sys


def main():
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <num1> <op> <num2>", file=sys.stderr)
        sys.exit(1)

    try:
        num1 = int(sys.argv[1])
    except ValueError:
        print(f"Error: invalid integer: {sys.argv[1]!r}", file=sys.stderr)
        sys.exit(1)

    op = sys.argv[2]

    try:
        num2 = int(sys.argv[3])
    except ValueError:
        print(f"Error: invalid integer: {sys.argv[3]!r}", file=sys.stderr)
        sys.exit(1)

    if op == "+":
        print(num1 + num2)
    elif op == "-":
        print(num1 - num2)
    elif op == "x":
        print(num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("Error: division by zero", file=sys.stderr)
            sys.exit(1)
        print(num1 // num2)
    elif op == "%":
        if num2 == 0:
            print("Error: division by zero", file=sys.stderr)
            sys.exit(1)
        print(num1 % num2)
    else:
        print(f"Unknown operator: {op}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
