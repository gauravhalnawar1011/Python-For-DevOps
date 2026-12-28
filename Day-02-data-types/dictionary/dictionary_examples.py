"""Dictionaries (`dict`): standalone practice examples."""

def example_01():
    """Creation and access."""
    server = {"name": "web01", "port": 8080, "status": "running"}
    print(server["name"])
    print(server.get("region", "unknown"))


def example_02():
    """Insert and update."""
    server = {"name": "web01", "port": 80}
    server["region"] = "ap-south-1"
    server.update({"port": 443})
    print(server)


def example_03():
    """Remove items."""
    server = {"name": "web01", "port": 80, "status": "running"}
    print(server.pop("status", None))
    del server["port"]
    print(server)


def example_04():
    """Views and iteration."""
    server = {"name": "web01", "port": 443}
    print(list(server.keys()))
    print(list(server.values()))
    for key, value in server.items():
        print(key, value)


def example_05():
    """Nested configuration."""
    config = {"database": {"host": "db01", "port": 5432}}
    print(config["database"]["host"])


def example_06():
    """Comprehension and counting."""
    statuses = ["running", "stopped", "running"]
    counts = {}
    for status in statuses:
        counts[status] = counts.get(status, 0) + 1
    print(counts)
    print({name: len(name) for name in ["web", "database"]})


def example_07():
    """Merge and shallow copy."""
    defaults = {"port": 80, "tls": False}
    overrides = {"port": 443, "tls": True}
    print(defaults | overrides)
    print(defaults.copy())


def example_08():
    """DevOps: API JSON parsing."""
    import json
    response = '{"instance_id": "i-example", "state": "running"}'
    instance = json.loads(response)
    print(instance["instance_id"], instance["state"])


if __name__ == "__main__":
    print("\n--- 1. Creation and access ---")
    example_01()
    print("\n--- 2. Insert and update ---")
    example_02()
    print("\n--- 3. Remove items ---")
    example_03()
    print("\n--- 4. Views and iteration ---")
    example_04()
    print("\n--- 5. Nested configuration ---")
    example_05()
    print("\n--- 6. Comprehension and counting ---")
    example_06()
    print("\n--- 7. Merge and shallow copy ---")
    example_07()
    print("\n--- 8. DevOps: API JSON parsing ---")
    example_08()
