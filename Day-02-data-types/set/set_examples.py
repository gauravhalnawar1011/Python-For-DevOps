"""Sets (`set`, `frozenset`): standalone practice examples."""

def example_01():
    """Creation and duplicates."""
    ports = {22, 80, 443, 80}
    print(sorted(ports))
    print(type(set()), type({}))


def example_02():
    """Mutation."""
    ports = {22, 80}
    ports.add(443)
    ports.update([8080, 8443])
    ports.discard(9999)
    ports.remove(22)
    print(sorted(ports))


def example_03():
    """Set algebra."""
    required = {22, 80, 443}
    actual = {22, 443, 8080}
    print(sorted(required | actual))
    print(sorted(required & actual))
    print(sorted(required - actual))
    print(sorted(required ^ actual))


def example_04():
    """Membership and subset."""
    allowed = {22, 80, 443}
    requested = {80, 443}
    print(443 in allowed)
    print(requested.issubset(allowed))
    print(requested.isdisjoint({8080}))


def example_05():
    """Frozen set."""
    required = frozenset([22, 443])
    policies = {required: "standard"}
    print(policies[required])


def example_06():
    """DevOps: compare desired and actual ports."""
    desired = {80, 443}
    observed = {22, 80}
    print("Missing:", sorted(desired - observed))
    print("Unexpected:", sorted(observed - desired))


if __name__ == "__main__":
    print("\n--- 1. Creation and duplicates ---")
    example_01()
    print("\n--- 2. Mutation ---")
    example_02()
    print("\n--- 3. Set algebra ---")
    example_03()
    print("\n--- 4. Membership and subset ---")
    example_04()
    print("\n--- 5. Frozen set ---")
    example_05()
    print("\n--- 6. DevOps: compare desired and actual ports ---")
    example_06()
