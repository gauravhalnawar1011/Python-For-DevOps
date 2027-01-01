"""Deployment-readiness simulation. No cloud operations."""

import math

ALLOWED_ENVIRONMENTS = {"dev", "staging", "production"}
REQUIRED_PORTS = {80, 443}


def utilization(used_gib, total_gib):
    if (
        not math.isfinite(used_gib)
        or not math.isfinite(total_gib)
        or total_gib <= 0
        or not 0 <= used_gib <= total_gib
    ):
        raise ValueError("Invalid disk capacity")
    return used_gib / total_gib * 100


def classify(usage):
    if usage >= 90:
        return "CRITICAL"
    if usage >= 80:
        return "WARNING"
    return "NORMAL"


def evaluate(server):
    usage = utilization(server["used_gib"], server["total_gib"])
    status = classify(usage)
    missing = sorted(REQUIRED_PORTS - server["ports"])
    ready = (
        server["environment"] in ALLOWED_ENVIRONMENTS
        and server["tests_passed"] is True
        and server["scan_passed"] is True
        and server["maintenance"] is False
        and status != "CRITICAL"
        and not missing
    )
    return usage, status, ready, missing


def main():
    servers = [
        dict(name="web01", environment="dev", used_gib=75, total_gib=100,
             tests_passed=True, scan_passed=True, maintenance=False,
             ports={80, 443}),
        dict(name="web02", environment="staging", used_gib=95, total_gib=100,
             tests_passed=True, scan_passed=True, maintenance=False,
             ports={80, 443}),
        dict(name="web03", environment="dev", used_gib=50, total_gib=100,
             tests_passed=False, scan_passed=True, maintenance=False,
             ports={80}),
    ]
    ready_count = 0
    for server in servers:
        usage, status, ready, missing = evaluate(server)
        if ready:
            ready_count += 1
        print(f"{server['name']}: disk={usage:.1f}%, status={status}, "
              f"ready={ready}, missing_ports={missing}")

    print(f"Ready: {ready_count}/{len(servers)}")


if __name__ == "__main__":
    main()
