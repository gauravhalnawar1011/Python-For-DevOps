"""Membership Operators — independent executable examples."""

def example_01():
    """Lists and tuples."""
    fruits = ["apple", "banana", "cherry"]
    colors = ("red", "green", "blue")
    print("banana" in fruits)
    print("yellow" not in colors)


def example_02():
    """String substring search."""
    log = "ERROR: connection failed"
    print("ERROR" in log)
    print("error" in log)
    print("error" in log.lower())


def example_03():
    """Dictionary keys, values and items."""
    server = {"name": "web01", "port": 443}
    print("name" in server)
    print("web01" in server)
    print("web01" in server.values())
    print(("port", 443) in server.items())


def example_04():
    """Sets and ranges."""
    allowed_ports = {80, 443}
    print(443 in allowed_ports)
    print(22 not in allowed_ports)
    print(8005 in range(8000, 8010))


def example_05():
    """DevOps: environment allowlist."""
    environment = "staging"
    allowed = {"dev", "staging", "production"}
    print(environment in allowed)


def example_06():
    """DevOps: log status filter."""
    logs = ["INFO started", "ERROR failed", "INFO retry"]
    errors = [line for line in logs if "ERROR" in line]
    print(errors)


def example_07():
    """Iterator consumption."""
    items = iter([1, 2, 3])
    print(2 in items)
    print(list(items))


def main():
    print("\n--- 1. Lists and tuples ---")
    example_01()
    print("\n--- 2. String substring search ---")
    example_02()
    print("\n--- 3. Dictionary keys, values and items ---")
    example_03()
    print("\n--- 4. Sets and ranges ---")
    example_04()
    print("\n--- 5. DevOps: environment allowlist ---")
    example_05()
    print("\n--- 6. DevOps: log status filter ---")
    example_06()
    print("\n--- 7. Iterator consumption ---")
    example_07()


if __name__ == "__main__":
    main()
