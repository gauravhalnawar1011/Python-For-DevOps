"""Relational Operators — independent executable examples."""

def example_01():
    """All comparisons."""
    a = 10
    b = 5

    print("a < b:", a < b)
    print("a > b:", a > b)
    print("a <= b:", a <= b)
    print("a >= b:", a >= b)
    print("a == b:", a == b)
    print("a != b:", a != b)


def example_02():
    """String and numeric comparisons."""
    print("web01" == "WEB01")
    print("web01".lower() == "WEB01".lower())
    print(10 == 10.0)
    print("10" == 10)


def example_03():
    """Chained comparisons."""
    port = 443
    print(1 <= port <= 65535)
    print(0 <= 85 <= 100)


def example_04():
    """Incompatible ordering."""
    try:
        print("10" < 20)
    except TypeError:
        print("Convert input to a compatible numeric type first")

    print(int("10") < 20)


def example_05():
    """Float comparisons."""
    import math

    print(0.1 + 0.2 == 0.3)
    print(math.isclose(0.1 + 0.2, 0.3))


def example_06():
    """DevOps: CPU threshold."""
    cpu_usage = 85

    if cpu_usage >= 90:
        print("CRITICAL")
    elif cpu_usage >= 80:
        print("WARNING")
    else:
        print("NORMAL")


def example_07():
    """MLOps: model promotion gate."""
    validation_score = 0.89
    minimum_score = 0.85

    print(validation_score >= minimum_score)


def main():
    print("\n--- 1. All comparisons ---")
    example_01()
    print("\n--- 2. String and numeric comparisons ---")
    example_02()
    print("\n--- 3. Chained comparisons ---")
    example_03()
    print("\n--- 4. Incompatible ordering ---")
    example_04()
    print("\n--- 5. Float comparisons ---")
    example_05()
    print("\n--- 6. DevOps: CPU threshold ---")
    example_06()
    print("\n--- 7. MLOps: model promotion gate ---")
    example_07()


if __name__ == "__main__":
    main()
