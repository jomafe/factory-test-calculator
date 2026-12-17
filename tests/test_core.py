import pytest

from calculator import add, subtract


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 5), (-1, 1, 0), (0, 0, 0), (1.5, 2.25, 3.75)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(5, 3, 2), (1, 3, -2), (0, 0, 0), (-1, -1, 0), (2.5, 0.5, 2.0)],
)
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected
