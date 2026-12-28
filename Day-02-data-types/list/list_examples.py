"""Lists (`list`): standalone practice examples."""

def example_01():
    """Creation and access."""
    servers = ["web01", "db01", "api01"]
    print(servers[0], servers[-1], servers[:2])
    print(len(servers))


def example_02():
    """Adding items."""
    servers = ["web01"]
    servers.append("web02")
    servers.extend(["db01", "db02"])
    servers.insert(1, "api01")
    print(servers)


def example_03():
    """Update and removal."""
    servers = ["web01", "db01", "api01"]
    servers[0] = "web02"
    servers.remove("db01")
    print(servers.pop())
    print(servers)


def example_04():
    """Sorting and reversing."""
    ports = [443, 22, 80]
    print(sorted(ports))
    print(ports)
    ports.sort(reverse=True)
    print(ports)
    ports.reverse()
    print(ports)


def example_05():
    """Count, index and membership."""
    ports = [80, 443, 80]
    print(ports.count(80), ports.index(443), 22 in ports)


def example_06():
    """Copy versus alias."""
    servers = ["web01"]
    alias = servers
    copy = servers.copy()
    alias.append("db01")
    print(servers, copy)


def example_07():
    """List comprehension."""
    servers = ["dev-web", "prod-api", "prod-db"]
    print([server for server in servers if server.startswith("prod")])


def example_08():
    """MLOps: basic metric summary."""
    scores = [0.81, 0.87, 0.89]
    print(f"Mean accuracy: {sum(scores) / len(scores):.2f}")


if __name__ == "__main__":
    print("\n--- 1. Creation and access ---")
    example_01()
    print("\n--- 2. Adding items ---")
    example_02()
    print("\n--- 3. Update and removal ---")
    example_03()
    print("\n--- 4. Sorting and reversing ---")
    example_04()
    print("\n--- 5. Count, index and membership ---")
    example_05()
    print("\n--- 6. Copy versus alias ---")
    example_06()
    print("\n--- 7. List comprehension ---")
    example_07()
    print("\n--- 8. MLOps: basic metric summary ---")
    example_08()
