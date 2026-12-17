"""Command line entry point: ``python -m calculator add 2 3``."""

import argparse
import math
import sys
from collections.abc import Callable, Sequence

from calculator.core import Number, add

OPERATIONS: dict[str, Callable[[Number, Number], Number]] = {
    "add": add,
}


def _number(text: str) -> Number:
    """Parse a finite int or float; argparse turns ValueError into exit 2."""
    try:
        return int(text)
    except ValueError:
        value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"not a finite number: {text}")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="calculator", description="A tiny calculator.")
    parser.add_argument("operation", choices=sorted(OPERATIONS))
    parser.add_argument("a", type=_number)
    parser.add_argument("b", type=_number)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = OPERATIONS[args.operation](args.a, args.b)
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
