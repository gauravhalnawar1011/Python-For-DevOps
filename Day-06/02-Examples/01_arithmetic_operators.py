"""Arithmetic Operators — independent executable examples."""

def example_01():
    """Basic arithmetic."""
    num1 = 10
    num2 = 5

    print("Addition:", num1 + num2)
    print("Subtraction:", num1 - num2)
    print("Multiplication:", num1 * num2)
    print("Division:", num1 / num2)


def example_02():
    """Floor division and modulus."""
    print(10 // 3)
    print(10 % 3)
    print(-10 // 3)
    print(-10 % 3)
    print(divmod(10, 3))


def example_03():
    """Exponentiation and unary operators."""
    print(2 ** 3)
    print(2 ** -2)
    print(-5)
    print(+5)
    print(-2 ** 2)
    print((-2) ** 2)


def example_04():
    """Strings and sequences."""
    print("web" + "-01")
    print("=" * 8)
    print([1, 2] + [3, 4])


def example_05():
    """Zero division and numeric precision."""
    import math

    try:
        print(10 / 0)
    except ZeroDivisionError:
        print("Cannot divide by zero")

    print(0.1 + 0.2)
    print(math.isclose(0.1 + 0.2, 0.3))


def example_06():
    """DevOps: disk utilization."""
    used_gib = 75
    total_gib = 100

    if total_gib <= 0:
        raise ValueError("Total capacity must be positive")

    usage = used_gib / total_gib * 100
    print(f"Disk usage: {usage:.1f}%")


def example_07():
    """DevOps: calculate instance batches."""
    instances = 23
    batch_size = 5

    full_batches = instances // batch_size
    remaining = instances % batch_size
    total_batches = full_batches + (1 if remaining else 0)

    print(full_batches, remaining, total_batches)


def example_08():
    """MLOps: calculate mean metric."""
    scores = [0.81, 0.87, 0.89]
    mean = sum(scores) / len(scores)
    print(f"Mean score: {mean:.3f}")


def example_09():
    """Cost estimation with Decimal."""
    from decimal import Decimal

    rate = Decimal("0.12")
    hours = Decimal("24")
    print(f"Illustrative cost: USD {rate * hours * 3:.2f}")


def main():
    print("\n--- 1. Basic arithmetic ---")
    example_01()
    print("\n--- 2. Floor division and modulus ---")
    example_02()
    print("\n--- 3. Exponentiation and unary operators ---")
    example_03()
    print("\n--- 4. Strings and sequences ---")
    example_04()
    print("\n--- 5. Zero division and numeric precision ---")
    example_05()
    print("\n--- 6. DevOps: disk utilization ---")
    example_06()
    print("\n--- 7. DevOps: calculate instance batches ---")
    example_07()
    print("\n--- 8. MLOps: calculate mean metric ---")
    example_08()
    print("\n--- 9. Cost estimation with Decimal ---")
    example_09()


if __name__ == "__main__":
    main()
