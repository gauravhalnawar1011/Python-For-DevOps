# DevOps Project — Deployment Readiness Simulator

## Scenario

Given mock application server inventory records, determine whether each server passes an illustrative readiness rule. No AWS API calls or infrastructure changes are made.

## Requirements

- Compute disk usage (arithmetic).
- Classify normal, warning and critical (comparisons).
- Check allowed environments (membership).
- Find missing ports (set difference).
- Combine tests, scan, maintenance and usage with explicit logical gates and identity checks for Boolean fields.
- Count ready servers (assignment).

## Run

From Day-06:

```bash
python3 04-Projects/deployment_readiness.py
```

## Expected output

```text
web01: disk=75.0%, status=NORMAL, ready=True, missing_ports=[]
web02: disk=95.0%, status=CRITICAL, ready=False, missing_ports=[]
web03: disk=50.0%, status=NORMAL, ready=False, missing_ports=[443]
Ready: 1/3
```

web01 passes the illustrative conditions; web02 is critical; web03 fails tests and is missing port 443. Port values are sample input data, not a real scan or a requirement to expose ports publicly. Real-world authorization and networking require separate controls.

## Test

```bash
python3 -m unittest discover -s 04-Projects -p "test_*.py" -v
```

## Extend

Add unsupported environments, maintenance cases and invalid capacity. Test exactly 80% and 90% usage. Make thresholds configurable. Calculate readiness percentage without dividing by zero on an empty inventory.

## Source files

- [deployment_readiness.py](deployment_readiness.py)
- [test_deployment_readiness.py](test_deployment_readiness.py)
