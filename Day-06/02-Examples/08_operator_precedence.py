"""Operator Precedence — independent executable examples."""

def example_01():
    """Arithmetic precedence."""
    print(5 + 3 * 2)
    print((5 + 3) * 2)


def example_02():
    """Associativity."""
    print(20 / 5 / 2)
    print(2 ** 3 ** 2)
    print((2 ** 3) ** 2)


def example_03():
    """Unary minus and powers."""
    print(-2 ** 2)
    print((-2) ** 2)
    print(2 ** -2)


def example_04():
    """Boolean precedence."""
    print(True or False and False)
    print((True or False) and False)
    print(not False and True)


def example_05():
    """Comparison chaining."""
    port = 443
    print(1 <= port <= 65535)
    print(1 <= port and port <= 65535)


def example_06():
    """Conditional expressions."""
    healthy = True
    status = "ready" if healthy else "not-ready"
    print(status)


def example_07():
    """DevOps: explicit deployment condition."""
    tests = False
    approved = False
    emergency = True

    print(tests and approved or emergency)
    print(tests and (approved or emergency))


def example_08():
    """DevOps: bit mask comparison."""
    flags = 0b011
    required = 0b001
    print((flags & required) == required)


def main():
    print("\n--- 1. Arithmetic precedence ---")
    example_01()
    print("\n--- 2. Associativity ---")
    example_02()
    print("\n--- 3. Unary minus and powers ---")
    example_03()
    print("\n--- 4. Boolean precedence ---")
    example_04()
    print("\n--- 5. Comparison chaining ---")
    example_05()
    print("\n--- 6. Conditional expressions ---")
    example_06()
    print("\n--- 7. DevOps: explicit deployment condition ---")
    example_07()
    print("\n--- 8. DevOps: bit mask comparison ---")
    example_08()


if __name__ == "__main__":
    main()
