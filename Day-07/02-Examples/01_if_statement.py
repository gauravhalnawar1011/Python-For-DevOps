"""If Statement: runnable classroom examples."""

def example_01():
    """Basic syntax."""
    x = 10
    if x > 5:
        print("x is greater than 5")


def example_02():
    """Sunday example."""
    day = "Sunday"
    if day.strip().lower() == "sunday":
        print("Sunday")


def example_03():
    """False condition."""
    day = "Monday"
    if day == "Sunday":
        print("Sunday")
    print("Program completed")


def example_04():
    """Truthiness."""
    servers = ["web01"]
    if servers:
        print("Inventory is available")


def example_05():
    """DevOps: alert on disk usage."""
    disk_usage = 92
    if disk_usage >= 90:
        print("Critical disk usage")


def example_06():
    """Independent conditions."""
    cpu = 91
    disk = 95
    if cpu >= 90:
        print("CPU alert")
    if disk >= 90:
        print("Disk alert")


def main():
    print("\n--- 1. Basic syntax ---")
    example_01()
    print("\n--- 2. Sunday example ---")
    example_02()
    print("\n--- 3. False condition ---")
    example_03()
    print("\n--- 4. Truthiness ---")
    example_04()
    print("\n--- 5. DevOps: alert on disk usage ---")
    example_05()
    print("\n--- 6. Independent conditions ---")
    example_06()


if __name__ == "__main__":
    main()
