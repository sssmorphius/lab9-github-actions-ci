"""Модульные тесты класса Calculator, запускаемые в CI/CD через GitHub Actions."""

import math
import pytest

from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


# --- add ---
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-2, -3, -5),
        (-2, 3, 1),
        (0, 0, 0),
        (0.1, 0.2, 0.3),
        (10**12, 10**12, 2 * 10**12),
    ],
    ids=["positive", "negative", "mixed-signs", "zeros", "floats", "large"],
)
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


# --- subtract ---
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 4, 6),
        (4, 10, -6),
        (-5, -3, -2),
        (0, 0, 0),
        (0.3, 0.1, 0.2),
    ],
    ids=["positive", "negative-result", "negatives", "zeros", "floats"],
)
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == pytest.approx(expected)


# --- multiply ---
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 4, 12),
        (-3, 4, -12),
        (-3, -4, 12),
        (7, 0, 0),
        (2.5, 4, 10.0),
    ],
    ids=["positive", "one-negative", "two-negatives", "by-zero", "float"],
)
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == pytest.approx(expected)


# --- divide ---
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (-9, 3, -3),
        (7, 2, 3.5),
        (1, 3, 1 / 3),
        (0, 5, 0),
    ],
    ids=["whole", "negative", "fraction", "periodic", "zero-dividend"],
)
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("zero", [0, 0.0], ids=["int-zero", "float-zero"])
def test_divide_by_zero_raises(calc, zero):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль невозможно"):
        calc.divide(10, zero)


# --- is_prime_number ---
@pytest.mark.parametrize("n", [2, 3, 5, 7, 13, 97, 7919])
def test_is_prime_number_true(calc, n):
    assert calc.is_prime_number(n) is True


@pytest.mark.parametrize("n", [-7, 0, 1, 4, 9, 15, 100, 7917])
def test_is_prime_number_false(calc, n):
    assert calc.is_prime_number(n) is False


def test_is_prime_number_matches_brute_force(calc):
    def brute_force(n):
        return n >= 2 and all(n % d for d in range(2, n))

    for n in range(-5, 200):
        assert calc.is_prime_number(n) == brute_force(n), n


# --- factorial ---
@pytest.mark.parametrize(
    "n, expected",
    [(0, 1), (1, 1), (5, 120), (10, 3628800)],
    ids=["0-1", "1-1", "5-120", "10-3628800"],
)
def test_factorial(calc, n, expected):
    assert calc.factorial(n) == expected


def test_factorial_matches_math(calc):
    for n in range(0, 15):
        assert calc.factorial(n) == math.factorial(n)


def test_factorial_negative_raises(calc):
    with pytest.raises(ValueError, match="Факториал определён только для неотрицательных чисел"):
        calc.factorial(-1)


# --- type checks ---
@pytest.mark.parametrize(
    "method, args",
    [
        ("add", ("2", 3)),
        ("subtract", (5, None)),
        ("multiply", (True, 2)),
        ("divide", ([10], 2)),
        ("is_prime_number", (7.0,)),
        ("factorial", ("5",)),
    ],
    ids=[
        "add-str",
        "subtract-none",
        "multiply-bool",
        "divide-list",
        "prime-float",
        "factorial-str",
    ],
)
def test_wrong_type_raises(calc, method, args):
    with pytest.raises(TypeError):
        getattr(calc, method)(*args)
