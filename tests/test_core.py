import pytest

from calculator import add, cube, is_even, is_negative, modulo, multiply, negate, square, subtract


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 5), (-1, 1, 0), (0, 0, 0), (1.5, 2.25, 3.75)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(5, 3, 2), (-1, 1, -2), (0, 0, 0), (3.75, 1.5, 2.25)],
)
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    ("a", "expected"),
    [(5, -5), (-3, 3), (0, 0), (1.5, -1.5)],
)
def test_negate(a, expected):
    assert negate(a) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 6), (-2, 3, -6), (0, 5, 0), (-2, -3, 6), (1.5, 2, 3.0)],
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize(
    ("a", "expected"),
    [(3, 9), (-3, 9), (0, 0), (1.5, 2.25)],
)
def test_square(a, expected):
    assert square(a) == expected


@pytest.mark.parametrize(
    ("a", "expected"),
    [(3, 27), (-3, -27), (0, 0), (1.5, 3.375)],
)
def test_cube(a, expected):
    assert cube(a) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(7, 3, 1), (6, 3, 0), (-7, 3, 2), (7, -3, -2), (7.5, 2, 1.5)],
)
def test_modulo(a, b, expected):
    assert modulo(a, b) == expected


@pytest.mark.parametrize(("a", "b"), [(5, 0), (5.0, 0.0)])
def test_modulo_by_zero(a, b):
    with pytest.raises(ZeroDivisionError):
        modulo(a, b)


@pytest.mark.parametrize(
    ("a", "expected"),
    [(5, False), (-5, True), (0, False), (1.5, False), (-1.5, True), (-0.0, False)],
)
def test_is_negative(a, expected):
    assert is_negative(a) is expected


@pytest.mark.parametrize(
    ("a", "expected"),
    [(4, True), (3, False), (0, True), (-2, True), (-3, False)],
)
def test_is_even(a, expected):
    assert is_even(a) is expected
