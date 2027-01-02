"""Match Case Statement: runnable classroom examples."""

def example_01():
    """Literal alternatives."""
    status = "running"
    match status:
        case "running":
            print("Instance running")
        case "stopped":
            print("Instance stopped")
        case _:
            print("Other state")


def example_02():
    """OR patterns."""
    status_code = 503
    match status_code:
        case 200 | 201:
            print("Success")
        case 401 | 403:
            print("Access issue")
        case 500 | 502 | 503:
            print("Server issue")
        case _:
            print("Other status")


def example_03():
    """CLI action routing."""
    action = "stop"
    match action:
        case "start":
            print("Plan start")
        case "stop":
            print("Plan stop")
        case "restart":
            print("Plan restart")
        case _:
            print("Unknown action")


def example_04():
    """Guard condition."""
    cpu = 85
    match cpu:
        case value if value >= 90:
            print("CRITICAL")
        case value if value >= 80:
            print("WARNING")
        case _:
            print("NORMAL")


def example_05():
    """Sequence pattern and capture."""
    command = ["deploy", "api"]
    match command:
        case ["deploy", service]:
            print(f"Plan deployment for {service}")
        case ["status", service]:
            print(f"Check {service}")
        case _:
            print("Unsupported command")


def example_06():
    """Mapping pattern: structured API data."""
    event = {"action": "deploy", "service": "api", "region": "ap-south-1"}
    match event:
        case {"action": "deploy", "service": str() as service}:
            print(f"Plan deploy: {service}")
        case {"action": "stop", "service": str() as service}:
            print(f"Plan stop: {service}")
        case _:
            print("Unsupported event")


def example_07():
    """No matching case."""
    operation = "delete"
    match operation:
        case "start":
            print("Start")
        case "stop":
            print("Stop")
    print("Finished")


def example_08():
    """No fallthrough."""
    state = "running"
    match state:
        case "running":
            print("First matching case")
        case _:
            print("Fallback")
    print("Done")


def example_09():
    """If versus match."""
    action = "restart"
    if action == "start":
        print("Start")
    elif action == "restart":
        print("Restart")
    else:
        print("Unknown")

    match action:
        case "start":
            print("Start")
        case "restart":
            print("Restart")
        case _:
            print("Unknown")


def main():
    print("\n--- 1. Literal alternatives ---")
    example_01()
    print("\n--- 2. OR patterns ---")
    example_02()
    print("\n--- 3. CLI action routing ---")
    example_03()
    print("\n--- 4. Guard condition ---")
    example_04()
    print("\n--- 5. Sequence pattern and capture ---")
    example_05()
    print("\n--- 6. Mapping pattern: structured API data ---")
    example_06()
    print("\n--- 7. No matching case ---")
    example_07()
    print("\n--- 8. No fallthrough ---")
    example_08()
    print("\n--- 9. If versus match ---")
    example_09()


if __name__ == "__main__":
    main()
