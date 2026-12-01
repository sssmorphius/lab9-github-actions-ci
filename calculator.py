"""Модуль с классом Calculator для автоматического тестирования в CI/CD (ЛР №9)."""


def _check_numbers(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Аргументы должны быть числами, а не bool")
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами (int или float)")


def _check_integer(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Аргумент должен быть целым числом (int)")


class Calculator:
    """Калькулятор с базовыми арифметическими и математическими операциями."""

    def add(self, a, b):
        _check_numbers(a, b)
        return a + b

    def subtract(self, a, b):
        _check_numbers(a, b)
        return a - b

    def multiply(self, a, b):
        _check_numbers(a, b)
        return a * b

    def divide(self, a, b):
        _check_numbers(a, b)
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    def is_prime_number(self, n):
        """True, если n — простое число. Числа меньше 2 простыми не считаются."""
        _check_integer(n)
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        divisor = 3
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 2
        return True

    def factorial(self, n):
        _check_integer(n)
        if n < 0:
            raise ValueError("Факториал определён только для неотрицательных чисел")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
