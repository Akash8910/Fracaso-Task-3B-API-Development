import pytest

from app.services import (
    add,
    subtract,
    multiply,
    divide,
    percentage,
    square_root,
    power,
    modulus,
    CalculatorError
)


def test_addition():
    assert add(20, 10) == 30


def test_subtraction():
    assert subtract(20, 10) == 10


def test_multiplication():
    assert multiply(20, 10) == 200


def test_division():
    assert divide(20, 5) == 4


def test_percentage():
    assert percentage(20, 200) == 40


def test_square_root():
    assert square_root(25) == 5


def test_power():
    assert power(2, 3) == 8


def test_modulus():
    assert modulus(20, 3) == 2


def test_division_by_zero():
    with pytest.raises(CalculatorError) as exc:
        divide(20, 0)

    assert exc.value.code == "DIVISION_BY_ZERO"


def test_modulus_by_zero():
    with pytest.raises(CalculatorError) as exc:
        modulus(20, 0)

    assert exc.value.code == "DIVISION_BY_ZERO"


def test_negative_square_root():
    with pytest.raises(CalculatorError) as exc:
        square_root(-25)

    assert exc.value.code == "INVALID_SQUARE_ROOT"


def test_negative_base_fractional_power():
    with pytest.raises(CalculatorError) as exc:
        power(-4, 0.5)

    assert exc.value.code == "INVALID_RESULT"


def test_decimal_addition():
    assert add(10.5, 5.5) == 16


def test_zero_multiplication():
    assert multiply(100, 0) == 0
