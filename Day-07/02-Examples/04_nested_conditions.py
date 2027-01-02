"""Nested and Logical Conditions: runnable classroom examples."""

def example_01():
    """Nested if."""
    is_authenticated = True
    is_authorized = False

    if is_authenticated:
        if is_authorized:
            print("Access granted")
        else:
            print("Access denied by policy")
    else:
        print("Authentication required")


def example_02():
    """Combined conditions."""
    tests_passed = True
    scan_passed = True
    maintenance = False
    if tests_passed and scan_passed and not maintenance:
        print("Demo checks passed")


def example_03():
    """Alternative conditions."""
    state = "degraded"
    if state == "failed" or state == "degraded":
        print("Investigate service")


def example_04():
    """Short circuit."""
    total_gib = 0
    used_gib = 10
    if total_gib > 0 and used_gib / total_gib >= 0.9:
        print("Critical")
    else:
        print("No critical result or capacity unavailable")


def example_05():
    """Guard clauses."""
    def classify_port(port):
        if not 1 <= port <= 65535:
            return "Invalid port"
        if port == 443:
            return "HTTPS convention"
        return "Other port"

    print(classify_port(443))
    print(classify_port(70000))


def example_06():
    """Avoid repeated branching."""
    environment = "dev"
    region = "ap-south-1"
    if environment in {"dev", "staging"} and region == "ap-south-1":
        print("Matches training policy")


def main():
    print("\n--- 1. Nested if ---")
    example_01()
    print("\n--- 2. Combined conditions ---")
    example_02()
    print("\n--- 3. Alternative conditions ---")
    example_03()
    print("\n--- 4. Short circuit ---")
    example_04()
    print("\n--- 5. Guard clauses ---")
    example_05()
    print("\n--- 6. Avoid repeated branching ---")
    example_06()


if __name__ == "__main__":
    main()
