def add(num1: float, num2: float) -> float:
    """Return the sum of two numbers."""
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """Return the difference between two numbers."""
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """Return the product of two numbers."""
    return num1 * num2


def divide(num1: float, num2: float) -> float:
    """Return the quotient, rejecting division by zero."""
    if num2 == 0:
        raise ValueError("The divisor must not be zero")

    return num1 / num2


def main() -> None:
    num1 = 10
    num2 = 5

    print("Addition:", add(num1, num2))
    print("Subtraction:", subtract(num1, num2))
    print("Multiplication:", multiply(num1, num2))
    print("Division:", divide(num1, num2))


if __name__ == "__main__":
    main()
