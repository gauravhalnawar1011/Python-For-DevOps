"""Ranges (`range`): standalone practice examples."""

def example_01():
    """Basic ranges."""
    print(list(range(5)))
    print(list(range(2, 6)))


def example_02():
    """Step and reverse."""
    print(list(range(2, 11, 2)))
    print(list(range(5, 0, -1)))


def example_03():
    """Index and membership."""
    ports = range(8000, 8010)
    print(ports[0], ports[-1], len(ports))
    print(8005 in ports)


def example_04():
    """DevOps: generate server names."""
    for number in range(1, 4):
        print(f"web-{number:02d}")


if __name__ == "__main__":
    print("\n--- 1. Basic ranges ---")
    example_01()
    print("\n--- 2. Step and reverse ---")
    example_02()
    print("\n--- 3. Index and membership ---")
    example_03()
    print("\n--- 4. DevOps: generate server names ---")
    example_04()
