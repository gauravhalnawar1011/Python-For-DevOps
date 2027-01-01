"""Bitwise Operators — independent executable examples."""

def example_01():
    """Binary representation."""
    a = 5
    b = 3
    print(f"{a:04b}")
    print(f"{b:04b}")
    print(f"{a & b:04b}")
    print(f"{a | b:04b}")
    print(f"{a ^ b:04b}")


def example_02():
    """Bitwise NOT and masking."""
    print(~5)
    print(f"{(~5) & 0b1111:04b}")


def example_03():
    """Shifting."""
    print(5 << 1)
    print(5 >> 1)
    print(-5 >> 1)


def example_04():
    """Flags."""
    READ = 0b001
    WRITE = 0b010
    EXECUTE = 0b100
    permissions = READ | WRITE

    print(bool(permissions & READ))
    print(bool(permissions & EXECUTE))
    permissions |= EXECUTE
    permissions &= ~WRITE
    print(f"{permissions:03b}")


def example_05():
    """DevOps: inspect a Unix-style permission mask."""
    import stat

    mode = 0o640
    print(bool(mode & stat.S_IRUSR))
    print(bool(mode & stat.S_IWUSR))
    print(bool(mode & stat.S_IXUSR))
    print(bool(mode & stat.S_IRGRP))


def example_06():
    """Distinguish logical and bitwise."""
    print(5 & 3)
    print(5 and 3)
    print(5 | 3)
    print(5 or 3)


def example_07():
    """DevOps: IP network mask concept."""
    import ipaddress

    address = ipaddress.IPv4Address("192.168.1.42")
    mask = ipaddress.IPv4Address("255.255.255.0")
    network = int(address) & int(mask)
    print(ipaddress.IPv4Address(network))
    print(ipaddress.ip_network("192.168.1.42/24", strict=False))


def main():
    print("\n--- 1. Binary representation ---")
    example_01()
    print("\n--- 2. Bitwise NOT and masking ---")
    example_02()
    print("\n--- 3. Shifting ---")
    example_03()
    print("\n--- 4. Flags ---")
    example_04()
    print("\n--- 5. DevOps: inspect a Unix-style permission mask ---")
    example_05()
    print("\n--- 6. Distinguish logical and bitwise ---")
    example_06()
    print("\n--- 7. DevOps: IP network mask concept ---")
    example_07()


if __name__ == "__main__":
    main()
