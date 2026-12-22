import math


class CalculatorError(Exception):
    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(message)


def validate_result(result):
    if isinstance(result, complex) or not math.isfinite(result):
        raise CalculatorError(
            "INVALID_RESULT",
            "The operation produced an invalid or non-finite result"
        )
    return result


def add(num1, num2):
    return validate_result(num1 + num2)


def subtract(num1, num2):
    return validate_result(num1 - num2)


def multiply(num1, num2):
    return validate_result(num1 * num2)


def divide(num1, num2):
    if num2 == 0:
        raise CalculatorError(
            "DIVISION_BY_ZERO",
            "Division by zero is not allowed"
        )
    return validate_result(num1 / num2)


def percentage(num1, num2):
    # Calculates num1 percent of num2
    return validate_result((num1 / 100) * num2)


def square_root(num1):
    if num1 < 0:
        raise CalculatorError(
            "INVALID_SQUARE_ROOT",
            "Square root of a negative number is not supported"
        )
    return validate_result(math.sqrt(num1))


def power(num1, num2):
    try:
        result = num1 ** num2
    except (OverflowError, ValueError):
        raise CalculatorError(
            "INVALID_RESULT",
            "The power operation could not produce a valid result"
        )

    return validate_result(result)


def modulus(num1, num2):
    if num2 == 0:
        raise CalculatorError(
            "DIVISION_BY_ZERO",
            "Division by zero is not allowed"
        )
    return validate_result(num1 % num2)
