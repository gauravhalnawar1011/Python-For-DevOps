"""Identity Operators — independent executable examples."""

def example_01():
    """Identity and equality."""
    original = [1, 2, 3]
    alias = original
    copy = [1, 2, 3]

    print(alias is original)
    print(copy is original)
    print(copy == original)
    print(copy is not original)


def example_02():
    """Mutable aliases."""
    servers = ["web01"]
    alias = servers
    alias.append("db01")
    print(servers)
    print(alias is servers)


def example_03():
    """Copy a list."""
    servers = ["web01"]
    snapshot = servers.copy()
    snapshot.append("db01")

    print(servers)
    print(snapshot)
    print(snapshot is servers)


def example_04():
    """None checks."""
    public_ip = None

    if public_ip is None:
        print("No public IP assigned")

    print(public_ip is not None)


def example_05():
    """DevOps: distinguish missing configuration."""
    retry_count = 0
    if retry_count is None:
        print("Use default retries")
    else:
        print(f"Retries configured: {retry_count}")


def example_06():
    """Objects with different values."""
    first = ["dev"]
    second = ["prod"]
    print(first is not second)
    print(first != second)


def main():
    print("\n--- 1. Identity and equality ---")
    example_01()
    print("\n--- 2. Mutable aliases ---")
    example_02()
    print("\n--- 3. Copy a list ---")
    example_03()
    print("\n--- 4. None checks ---")
    example_04()
    print("\n--- 5. DevOps: distinguish missing configuration ---")
    example_05()
    print("\n--- 6. Objects with different values ---")
    example_06()


if __name__ == "__main__":
    main()
