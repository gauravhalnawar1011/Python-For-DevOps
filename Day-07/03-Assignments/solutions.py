"""Reference solutions for conditional statements."""


def classify_cpu(cpu):
    if not 0 <= cpu <= 100:
        return "INVALID"
    if cpu >= 90:
        return "CRITICAL"
    if cpu >= 80:
        return "WARNING"
    return "NORMAL"


def route(action):
    match action:
        case "start":
            return "Plan start"
        case "stop":
            return "Plan stop"
        case "restart":
            return "Plan restart"
        case _:
            return "Unknown"


def http_category(code):
    match code:
        case 200 | 201:
            return "Success"
        case 401 | 403:
            return "Access issue"
        case 500 | 503:
            return "Server issue"
        case _:
            return "Other"


def plan_event(event):
    match event:
        case {"action": "deploy", "service": str() as service} if service.strip():
            return f"Plan deploy {service}"
        case _:
            return "Invalid event"


def main():
    day = " Sunday "
    if day.strip().lower() == "sunday":
        print("Sunday")

    port = 443
    if 1 <= port <= 65535:
        print("Valid")
    else:
        print("Invalid")

    print(classify_cpu(85))
    print(classify_cpu(101))

    for tests, scan, maintenance in [(True, True, False), (True, False, False)]:
        print(tests and scan and not maintenance)

    authenticated, authorized = True, False
    if authenticated:
        if authorized:
            print("Access granted")
        else:
            print("Not authorized")
    else:
        print("Authenticate")

    timeout = 0
    print(30 if timeout is None else timeout)
    print(route("restart"))
    print(http_category(503))
    print(plan_event({"action": "deploy", "service": "api"}))
    print(plan_event({"action": "deploy", "service": 42}))
    # For interactive input, see 02-Examples/07_sunday_input.py.
    # For Task 10, see 04-Projects/ec2_instance_check.py.


if __name__ == "__main__":
    main()
