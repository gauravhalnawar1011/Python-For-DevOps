# Conditional Expressions in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/05_conditional_expressions.py)

## What and why?

A conditional expression selects one value based on a condition. The syntax is value_if_true if condition else value_if_false. It is often called a ternary expression.

## Syntax and practical examples

### 1. Simple expression

Only the selected value expression is evaluated.

```python
cpu = 85
status = "WARNING" if cpu >= 80 else "NORMAL"
print(status)
```

**Expected output:**

```text
WARNING
```

### 2. Equivalent if-else

Both forms produce the same value. Use a statement when a branch does several things.

```python
healthy = True
if healthy:
    status = "ready"
else:
    status = "not-ready"
print(status)
print("ready" if healthy else "not-ready")
```

**Expected output:**

```text
ready
ready
```

### 3. Missing optional value

An explicit None check preserves the distinction between absent and falsy values.

```python
public_ip = None
private_ip = "10.0.1.20"
endpoint = private_ip if public_ip is None else public_ip
print(endpoint)
```

**Expected output:**

```text
10.0.1.20
```

### 4. Avoid unsafe division

Only the chosen branch runs. None indicates an unavailable result, not zero utilization.

```python
total = 0
used = 20
usage = used / total * 100 if total > 0 else None
print(usage)
```

**Expected output:**

```text
None
```

### 5. DevOps: display configuration

This selects a label; it does not enable TLS.

```python
https_enabled = True
protocol = "https" if https_enabled else "http"
print(protocol)
```

**Expected output:**

```text
https
```

### 6. Prefer readable multiway conditions

Avoid nested ternary expressions when a multi-branch statement is easier to understand.

```python
cpu = 95
if cpu >= 90:
    status = "CRITICAL"
elif cpu >= 80:
    status = "WARNING"
else:
    status = "NORMAL"
print(status)
```

**Expected output:**

```text
CRITICAL
```

## Best practices and common mistakes

- Use conditional expressions for short value selection rather than multi-step side effects.
- Avoid nested ternaries; prefer if/elif/else.
- Use parentheses where expression grouping could be unclear.

## Practice exercises

- [ ] Select a protocol label from a flag.
- [ ] Choose a default value only when the source is None.
- [ ] Rewrite a simple conditional expression as an if/else statement.

## Run

```bash
python3 02-Examples/05_conditional_expressions.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
