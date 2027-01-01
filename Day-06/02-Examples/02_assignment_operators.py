"""Assignment Operators — independent executable examples."""

def example_01():
    """Basic and augmented assignment."""
    total = 10
    total += 5
    total -= 3
    total *= 2
    total /= 4
    print("Final total:", total)


def example_02():
    """Independent arithmetic updates."""
    count = 10
    count //= 3
    print(count)
    count = 10
    count %= 3
    print(count)
    count = 10
    count **= 2
    print(count)


def example_03():
    """Bitwise and shift assignment."""
    flags = 0b0101
    flags |= 0b0010
    print(bin(flags))
    flags &= 0b0110
    print(bin(flags))
    flags ^= 0b0010
    print(bin(flags))
    flags <<= 1
    print(bin(flags))
    flags >>= 1
    print(bin(flags))


def example_04():
    """Multiple assignment and unpacking."""
    region, environment = "ap-south-1", "dev"
    primary, secondary = "web01", "web02"
    primary, secondary = secondary, primary
    print(region, environment)
    print(primary, secondary)


def example_05():
    """Mutability and aliasing."""
    servers = ["web01"]
    alias = servers
    servers += ["web02"]
    print(alias)
    servers = servers + ["db01"]
    print(alias)
    print(servers)


def example_06():
    """Assignment expression (optional)."""
    if (name_length := len("web01")) > 3:
        print(name_length)


def example_07():
    """DevOps: retry counter."""
    attempts = 0
    MAX_ATTEMPTS = 3

    for _ in range(MAX_ATTEMPTS):
        attempts += 1
        print(f"Attempt {attempts}")


def example_08():
    """DevOps: accumulate deployment totals."""
    successful = 0
    failed = 0

    for status in ["success", "failed", "success"]:
        if status == "success":
            successful += 1
        else:
            failed += 1

    print(successful, failed)


def main():
    print("\n--- 1. Basic and augmented assignment ---")
    example_01()
    print("\n--- 2. Independent arithmetic updates ---")
    example_02()
    print("\n--- 3. Bitwise and shift assignment ---")
    example_03()
    print("\n--- 4. Multiple assignment and unpacking ---")
    example_04()
    print("\n--- 5. Mutability and aliasing ---")
    example_05()
    print("\n--- 6. Assignment expression (optional) ---")
    example_06()
    print("\n--- 7. DevOps: retry counter ---")
    example_07()
    print("\n--- 8. DevOps: accumulate deployment totals ---")
    example_08()


if __name__ == "__main__":
    main()
