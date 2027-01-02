"""If Elif Else Statement: runnable classroom examples."""

def example_01():
    """Multiple conditions."""
    x = 10
    if x > 15:
        print("x is greater than 15")
    elif x > 5:
        print("x is greater than 5 but not greater than 15")
    else:
        print("x is not greater than 5")


def example_02():
    """DevOps: CPU severity."""
    cpu = 85
    if cpu >= 90:
        print("CRITICAL")
    elif cpu >= 80:
        print("WARNING")
    else:
        print("NORMAL")


def example_03():
    """Three environments."""
    environment = "staging"
    if environment == "dev":
        print("Development")
    elif environment == "staging":
        print("Staging")
    elif environment == "production":
        print("Production")
    else:
        print("Unsupported environment")


def example_04():
    """Why order matters."""
    usage = 95
    if usage >= 80:
        print("WARNING")
    elif usage >= 90:
        print("CRITICAL")


def example_05():
    """No fallback."""
    status = "pending"
    if status == "running":
        print("Active")
    elif status == "stopped":
        print("Inactive")
    print("Status checked")


def example_06():
    """Separate if vs elif."""
    value = 10
    if value > 0:
        print("Positive")
    if value > 5:
        print("Greater than five")
    if value > 0:
        print("First branch")
    elif value > 5:
        print("Second branch")


def main():
    print("\n--- 1. Multiple conditions ---")
    example_01()
    print("\n--- 2. DevOps: CPU severity ---")
    example_02()
    print("\n--- 3. Three environments ---")
    example_03()
    print("\n--- 4. Why order matters ---")
    example_04()
    print("\n--- 5. No fallback ---")
    example_05()
    print("\n--- 6. Separate if vs elif ---")
    example_06()


if __name__ == "__main__":
    main()
