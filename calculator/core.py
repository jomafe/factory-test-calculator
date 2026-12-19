"""Arithmetic operations.

Addition, subtraction, multiplication, negation, squaring, cubing, modulo,
the is-negative check and the is-even check exist today.
Further operations are added through factory jobs (issues labeled ``factory``).
"""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of ``a`` and ``b``."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of ``a`` and ``b``."""
    return a * b


def negate(a: Number) -> Number:
    """Return the negation of ``a``."""
    return -a


def square(a: Number) -> Number:
    """Return the square of ``a``."""
    return a * a


def cube(a: Number) -> Number:
    """Return the cube of ``a``."""
    return a * a * a


def modulo(a: Number, b: Number) -> Number:
    """Return the remainder of ``a`` divided by ``b``."""
    return a % b


def is_negative(a: Number) -> bool:
    """Return True when ``a`` is below zero."""
    return a < 0


def is_even(a: int) -> bool:
    """Return True when ``a`` is divisible by two."""
    return a % 2 == 0
