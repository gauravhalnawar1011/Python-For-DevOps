# Nested and Logical Conditions in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/04_nested_conditions.py)

## What and why?

A nested if is a condition inside another conditional body. This is useful when an inner decision depends on an outer decision. Logical operators can combine related checks without deep nesting.

## Syntax and practical examples

### 1. Nested if

The inner check executes only after the outer condition passes. This is illustrative, not an authentication system.

```python
is_authenticated = True
is_authorized = False

if is_authenticated:
    if is_authorized:
        print("Access granted")
    else:
        print("Access denied by policy")
else:
    print("Authentication required")
```

**Expected output:**

```text
Access denied by policy
```

### 2. Combined conditions

Use and when all conditions are required.

```python
tests_passed = True
scan_passed = True
maintenance = False
if tests_passed and scan_passed and not maintenance:
    print("Demo checks passed")
```

**Expected output:**

```text
Demo checks passed
```

### 3. Alternative conditions

For fixed alternatives, state in {'failed', 'degraded'} is often clearer.

```python
state = "degraded"
if state == "failed" or state == "degraded":
    print("Investigate service")
```

**Expected output:**

```text
Investigate service
```

### 4. Short circuit

The second operand is skipped when the first is false; validate missing capacity explicitly in real monitoring.

```python
total_gib = 0
used_gib = 10
if total_gib > 0 and used_gib / total_gib >= 0.9:
    print("Critical")
else:
    print("No critical result or capacity unavailable")
```

**Expected output:**

```text
No critical result or capacity unavailable
```

### 5. Guard clauses

Early returns keep the common path flat. A port alone does not establish what protocol is actually running.

```python
def classify_port(port):
    if not 1 <= port <= 65535:
        return "Invalid port"
    if port == 443:
        return "HTTPS convention"
    return "Other port"

print(classify_port(443))
print(classify_port(70000))
```

**Expected output:**

```text
HTTPS convention
Invalid port
```

### 6. Avoid repeated branching

Combine related simple conditions while preserving clarity.

```python
environment = "dev"
region = "ap-south-1"
if environment in {"dev", "staging"} and region == "ap-south-1":
    print("Matches training policy")
```

**Expected output:**

```text
Matches training policy
```

## Best practices and common mistakes

- Avoid deeply nested code; use guard clauses and reusable functions.
- Use parentheses and named intermediate conditions for complex logic.
- Do not confuse and/or with bitwise &/|.

## Practice exercises

- [ ] Write a gate requiring passed checks and no maintenance.
- [ ] Reject invalid capacity using an early return.
- [ ] Refactor a nested if with a simple combined Boolean condition.

## Run

```bash
python3 02-Examples/04_nested_conditions.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
