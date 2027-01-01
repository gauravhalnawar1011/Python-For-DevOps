"""Logical Operators — independent executable examples."""

def example_01():
    """Boolean operations."""
    x = True
    y = False
    print(x and y)
    print(x or y)
    print(not x)
    print(not y)


def example_02():
    """Truth table."""
    for a in (False, True):
        for b in (False, True):
            print(a, b, a and b, a or b)


def example_03():
    """Truthiness."""
    print(bool(0), bool([]), bool(None), bool(""))
    print(bool("False"))
    print("web01" and "ready")
    print("" or "default")


def example_04():
    """Short-circuit evaluation."""
    total = 0
    used = 10
    print(total != 0 and used / total > 0.8)
    print(True or (1 / 0 > 0))


def example_05():
    """DevOps: deployment readiness."""
    tests_passed = True
    image_scanned = True
    maintenance_mode = False

    ready = tests_passed and image_scanned and not maintenance_mode
    print(f"Ready: {ready}")


def example_06():
    """Any and all."""
    checks = [True, False, True]
    print(any(checks))
    print(all(checks))
    print(all([]), any([]))


def example_07():
    """None versus falsy values."""
    timeout = 0
    default_timeout = 30

    print(timeout or default_timeout)
    print(default_timeout if timeout is None else timeout)


def main():
    print("\n--- 1. Boolean operations ---")
    example_01()
    print("\n--- 2. Truth table ---")
    example_02()
    print("\n--- 3. Truthiness ---")
    example_03()
    print("\n--- 4. Short-circuit evaluation ---")
    example_04()
    print("\n--- 5. DevOps: deployment readiness ---")
    example_05()
    print("\n--- 6. Any and all ---")
    example_06()
    print("\n--- 7. None versus falsy values ---")
    example_07()


if __name__ == "__main__":
    main()
