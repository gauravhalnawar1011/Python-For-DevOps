"""Booleans (`bool`): standalone practice examples."""

def example_01():
    """Boolean values and comparisons."""
    is_running = True
    print(is_running, type(is_running))
    print(75 > 90, 443 == 443, 80 != 443)


def example_02():
    """Truthiness."""
    print(bool(0), bool(1), bool(""))
    print(bool([]), bool({}), bool(None))
    print(bool("False"))


def example_03():
    """Logical operators."""
    healthy = True
    maintenance = False
    print(healthy and not maintenance)
    print(healthy or maintenance)


def example_04():
    """All and any."""
    checks = [True, True, False]
    print(all(checks), any(checks))
    print(all([]), any([]))


def example_05():
    """DevOps: parse environment flags."""
    flag = "TRUE"
    enabled = flag.strip().lower() in {"true", "1", "yes"}
    print(enabled)


def example_06():
    """DevOps: readiness check."""
    cpu = 45
    disk = 70
    ready = cpu < 80 and disk < 85
    print("Ready:", ready)


if __name__ == "__main__":
    print("\n--- 1. Boolean values and comparisons ---")
    example_01()
    print("\n--- 2. Truthiness ---")
    example_02()
    print("\n--- 3. Logical operators ---")
    example_03()
    print("\n--- 4. All and any ---")
    example_04()
    print("\n--- 5. DevOps: parse environment flags ---")
    example_05()
    print("\n--- 6. DevOps: readiness check ---")
    example_06()
