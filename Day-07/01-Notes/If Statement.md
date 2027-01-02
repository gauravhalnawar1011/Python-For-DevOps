# If Statement in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/01_if_statement.py)

## What and why?

An if statement checks a condition and runs its indented body only when the result is truthy. If it is false, Python skips that body and continues with the next statement. Use it when action is needed only for one condition.

## Syntax and practical examples

### 1. Basic syntax

Use a colon after the condition and four spaces for the body.

```python
x = 10
if x > 5:
    print("x is greater than 5")
```

**Expected output:**

```text
x is greater than 5
```

### 2. Sunday example

Normalize user input if capitalization and surrounding whitespace should not matter.

```python
day = "Sunday"
if day.strip().lower() == "sunday":
    print("Sunday")
```

**Expected output:**

```text
Sunday
```

### 3. False condition

The Sunday branch is skipped. Without the final print, there would be no output.

```python
day = "Monday"
if day == "Sunday":
    print("Sunday")
print("Program completed")
```

**Expected output:**

```text
Program completed
```

### 4. Truthiness

Non-empty containers are truthy. An empty list would skip the block.

```python
servers = ["web01"]
if servers:
    print("Inventory is available")
```

**Expected output:**

```text
Inventory is available
```

### 5. DevOps: alert on disk usage

The 90% threshold is illustrative; real alert policies depend on the workload.

```python
disk_usage = 92
if disk_usage >= 90:
    print("Critical disk usage")
```

**Expected output:**

```text
Critical disk usage
```

### 6. Independent conditions

Both independent if statements can run. An if/elif chain selects only one branch.

```python
cpu = 91
disk = 95
if cpu >= 90:
    print("CPU alert")
if disk >= 90:
    print("Disk alert")
```

**Expected output:**

```text
CPU alert
Disk alert
```

## Best practices and common mistakes

- Use == for value equality, not =.
- Use meaningful condition names and do not write if enabled == True unnecessarily.
- Don't use an empty block; use pass only for an intentional placeholder.

## Practice exercises

- [ ] Print Sunday only for that day.
- [ ] Create an alert when disk usage reaches 90.
- [ ] Show why two independent if statements may both run.

## Run

```bash
python3 02-Examples/01_if_statement.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
