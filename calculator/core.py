"""Arithmetic operations.

Only addition exists today. Further operations are added through factory
jobs (issues labeled ``factory``).
"""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``."""
    return a + b
