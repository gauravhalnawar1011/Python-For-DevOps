"""Numeric types (`int`, `float`, `complex`): standalone practice examples."""

def example_01():
    """Creating numbers."""
    count = 10
    cpu = 75.5
    value = 2 + 3j
    print(type(count), type(cpu), type(value))
    print(value.real, value.imag)


def example_02():
    """Arithmetic."""
    a = 5.0
    b = 2.5
    print(a + b, a - b, a * b, a / b)
    print(2 ** 3)


def example_03():
    """Floor division and remainder."""
    print(10 // 3, 10 % 3)
    print(-10 // 3)
    print(divmod(17, 5))


def example_04():
    """Built-in functions."""
    print(abs(-7))
    print(round(3.14159265359, 2))
    print(min(10, 20), max(10, 20))
    print(sum([10, 20, 30]))


def example_05():
    """Conversion."""
    print(int("8080"))
    print(float("75.5"))
    print(int(5.9))
    print(complex(2, 3))


def example_06():
    """Floating-point precision."""
    import math
    print(0.1 + 0.2)
    print(math.isclose(0.1 + 0.2, 0.3))
    print(math.sqrt(64))


def example_07():
    """Exact decimal arithmetic."""
    from decimal import Decimal
    print(Decimal("0.1") + Decimal("0.2"))


def example_08():
    """DevOps: disk utilization."""
    total_gib = 100
    used_gib = 73.5
    print(f"Disk usage: {used_gib / total_gib * 100:.2f}%")


def example_09():
    """DevOps: estimated instance cost."""
    from decimal import Decimal
    rate = Decimal("0.12")
    print(f"Daily compute estimate: USD {rate * 3 * 24:.2f}")


if __name__ == "__main__":
    print("\n--- 1. Creating numbers ---")
    example_01()
    print("\n--- 2. Arithmetic ---")
    example_02()
    print("\n--- 3. Floor division and remainder ---")
    example_03()
    print("\n--- 4. Built-in functions ---")
    example_04()
    print("\n--- 5. Conversion ---")
    example_05()
    print("\n--- 6. Floating-point precision ---")
    example_06()
    print("\n--- 7. Exact decimal arithmetic ---")
    example_07()
    print("\n--- 8. DevOps: disk utilization ---")
    example_08()
    print("\n--- 9. DevOps: estimated instance cost ---")
    example_09()
