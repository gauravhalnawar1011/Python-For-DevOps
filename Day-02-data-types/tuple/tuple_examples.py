"""Tuples (`tuple`): standalone practice examples."""

def example_01():
    """Creation and single item."""
    regions = ("ap-south-1", "us-east-1")
    single = ("ap-south-1",)
    print(regions, type(single), type(("ap-south-1")))


def example_02():
    """Access and methods."""
    ports = (22, 80, 443, 80)
    print(ports[0], ports[-1], ports[1:3])
    print(ports.count(80), ports.index(443))


def example_03():
    """Unpacking."""
    endpoint = ("web01", 8080)
    host, port = endpoint
    print(f"{host}:{port}")


def example_04():
    """Mutable members."""
    record = ("web01", ["healthy"])
    record[1].append("checked")
    print(record)


def example_05():
    """DevOps: dictionary keys."""
    inventory = {("ap-south-1", "web01"): "running"}
    print(inventory[("ap-south-1", "web01")])


def example_06():
    """MLOps: shape representation."""
    shape = (1000, 12)
    rows, features = shape
    print(rows, features)


if __name__ == "__main__":
    print("\n--- 1. Creation and single item ---")
    example_01()
    print("\n--- 2. Access and methods ---")
    example_02()
    print("\n--- 3. Unpacking ---")
    example_03()
    print("\n--- 4. Mutable members ---")
    example_04()
    print("\n--- 5. DevOps: dictionary keys ---")
    example_05()
    print("\n--- 6. MLOps: shape representation ---")
    example_06()
