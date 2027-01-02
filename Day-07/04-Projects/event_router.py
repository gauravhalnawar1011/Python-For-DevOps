"""Route mock infrastructure events using match-case and if conditions."""


def route_event(event):
    match event:
        case {"action": "deploy", "service": str() as service,
              "environment": str() as environment}:
            if not service.strip():
                return "Reject: empty service"
            if environment not in {"dev", "staging", "production"}:
                return "Reject: unsupported environment"
            return f"PLAN: deploy {service} to {environment}"
        case {"action": "status", "service": str() as service}:
            if not service.strip():
                return "Reject: empty service"
            return f"PLAN: check status of {service}"
        case _:
            return "Reject: unsupported event"


def main():
    sample_events = [
        {"action": "deploy", "service": "api", "environment": "dev"},
        {"action": "deploy", "service": "api", "environment": "qa"},
        {"action": "status", "service": "api"},
        {"action": "stop", "service": "api"},
    ]
    for event in sample_events:
        print(route_event(event))


if __name__ == "__main__":
    main()
