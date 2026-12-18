"""Arithmetic operations.

Addition, subtraction and negation exist today. Further operations are added through factory
jobs (issues labeled ``factory``).
"""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of ``a`` and ``b``."""
    return a - b


def negate(a: Number) -> Number:
    """Return the negation of ``a``."""
    return -a
