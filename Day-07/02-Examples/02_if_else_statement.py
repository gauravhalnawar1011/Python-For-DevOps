"""If Else Statement: runnable classroom examples."""

def example_01():
    """Two paths."""
    x = 3
    if x > 5:
        print("x is greater than 5")
    else:
        print("x is not greater than 5")


def example_02():
    """Day validation."""
    day = "Monday"
    if day.lower() == "sunday":
        print("Sunday")
    else:
        print("Not Sunday")


def example_03():
    """DevOps: EC2 training allowlist."""
    instance_type = "t2.micro"
    if instance_type == "t2.micro":
        print("Instance type allowed by training policy")
    else:
        print("Instance type not allowed by training policy")


def example_04():
    """Boolean readiness."""
    is_running = False
    if is_running:
        print("Service running")
    else:
        print("Service not running")


def example_05():
    """Check a range."""
    port = 70000
    if 1 <= port <= 65535:
        print("Valid port")
    else:
        print("Invalid port")


def example_06():
    """MLOps: quality threshold."""
    score = 0.82
    minimum = 0.85
    if score >= minimum:
        print("Model meets demo threshold")
    else:
        print("Model needs review")


def main():
    print("\n--- 1. Two paths ---")
    example_01()
    print("\n--- 2. Day validation ---")
    example_02()
    print("\n--- 3. DevOps: EC2 training allowlist ---")
    example_03()
    print("\n--- 4. Boolean readiness ---")
    example_04()
    print("\n--- 5. Check a range ---")
    example_05()
    print("\n--- 6. MLOps: quality threshold ---")
    example_06()


if __name__ == "__main__":
    main()
