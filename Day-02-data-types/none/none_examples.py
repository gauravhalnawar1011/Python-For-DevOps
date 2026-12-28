"""None (`NoneType`): standalone practice examples."""

def example_01():
    """Create and inspect."""
    public_ip = None
    print(public_ip, type(public_ip))
    print(public_ip is None)


def example_02():
    """Distinguish empty values."""
    print(None == 0, None == False, None == "")
    print(bool(None), bool(""))


def example_03():
    """Missing dictionary keys."""
    server = {"public_ip": None}
    print(server.get("public_ip"))
    print(server.get("region"))
    print("public_ip" in server, "region" in server)


def example_04():
    """Functions without return values."""
    def report():
        print("Report complete")

    result = report()
    print(result is None)


def example_05():
    """DevOps: select an endpoint."""
    public_ip = None
    private_ip = "10.0.1.20"
    endpoint = private_ip if public_ip is None else public_ip
    print(endpoint)


if __name__ == "__main__":
    print("\n--- 1. Create and inspect ---")
    example_01()
    print("\n--- 2. Distinguish empty values ---")
    example_02()
    print("\n--- 3. Missing dictionary keys ---")
    example_03()
    print("\n--- 4. Functions without return values ---")
    example_04()
    print("\n--- 5. DevOps: select an endpoint ---")
    example_05()
