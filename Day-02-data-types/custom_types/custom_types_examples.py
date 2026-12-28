"""Custom types (classes and dataclasses): standalone practice examples."""

def example_01():
    """Class and instance."""
    class Server:
        def __init__(self, name, port):
            self.name = name
            self.port = port

    server = Server("web01", 443)
    print(server.name, server.port)
    print(isinstance(server, Server))


def example_02():
    """Instance method."""
    class Server:
        def __init__(self, name, port):
            self.name = name
            self.port = port

        def endpoint(self):
            return f"{self.name}:{self.port}"

    print(Server("api01", 8080).endpoint())


def example_03():
    """Dataclass."""
    from dataclasses import dataclass

    @dataclass
    class Resource:
        name: str
        region: str

    resource = Resource("web01", "ap-south-1")
    print(resource.name, resource.region)


def example_04():
    """MLOps: represent experiment results."""
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Experiment:
        model: str
        accuracy: float

    result = Experiment("baseline", 0.87)
    print(result.model, result.accuracy)


if __name__ == "__main__":
    print("\n--- 1. Class and instance ---")
    example_01()
    print("\n--- 2. Instance method ---")
    example_02()
    print("\n--- 3. Dataclass ---")
    example_03()
    print("\n--- 4. MLOps: represent experiment results ---")
    example_04()
