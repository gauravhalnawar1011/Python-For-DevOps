"""Conditional Expressions: runnable classroom examples."""

def example_01():
    """Simple expression."""
    cpu = 85
    status = "WARNING" if cpu >= 80 else "NORMAL"
    print(status)


def example_02():
    """Equivalent if-else."""
    healthy = True
    if healthy:
        status = "ready"
    else:
        status = "not-ready"
    print(status)
    print("ready" if healthy else "not-ready")


def example_03():
    """Missing optional value."""
    public_ip = None
    private_ip = "10.0.1.20"
    endpoint = private_ip if public_ip is None else public_ip
    print(endpoint)


def example_04():
    """Avoid unsafe division."""
    total = 0
    used = 20
    usage = used / total * 100 if total > 0 else None
    print(usage)


def example_05():
    """DevOps: display configuration."""
    https_enabled = True
    protocol = "https" if https_enabled else "http"
    print(protocol)


def example_06():
    """Prefer readable multiway conditions."""
    cpu = 95
    if cpu >= 90:
        status = "CRITICAL"
    elif cpu >= 80:
        status = "WARNING"
    else:
        status = "NORMAL"
    print(status)


def main():
    print("\n--- 1. Simple expression ---")
    example_01()
    print("\n--- 2. Equivalent if-else ---")
    example_02()
    print("\n--- 3. Missing optional value ---")
    example_03()
    print("\n--- 4. Avoid unsafe division ---")
    example_04()
    print("\n--- 5. DevOps: display configuration ---")
    example_05()
    print("\n--- 6. Prefer readable multiway conditions ---")
    example_06()


if __name__ == "__main__":
    main()
