# If Else Statement in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/02_if_else_statement.py)

## What and why?

An if/else statement selects between two paths. Exactly one of the branches executes when control reaches the statement normally.

## Syntax and practical examples

### 1. Two paths

The else branch is the fallback, not a separate condition.

```python
x = 3
if x > 5:
    print("x is greater than 5")
else:
    print("x is not greater than 5")
```

**Expected output:**

```text
x is not greater than 5
```

### 2. Day validation

Use if alone when there should be no fallback message.

```python
day = "Monday"
if day.lower() == "sunday":
    print("Sunday")
else:
    print("Not Sunday")
```

**Expected output:**

```text
Not Sunday
```

### 3. DevOps: EC2 training allowlist

This is an illustrative course rule, not a claim that an EC2 type is currently free or supported in every account.

```python
instance_type = "t2.micro"
if instance_type == "t2.micro":
    print("Instance type allowed by training policy")
else:
    print("Instance type not allowed by training policy")
```

**Expected output:**

```text
Instance type allowed by training policy
```

### 4. Boolean readiness

Avoid treating a text string such as 'false' as an actual Boolean.

```python
is_running = False
if is_running:
    print("Service running")
else:
    print("Service not running")
```

**Expected output:**

```text
Service not running
```

### 5. Check a range

Check boundaries including the minimum and maximum.

```python
port = 70000
if 1 <= port <= 65535:
    print("Valid port")
else:
    print("Invalid port")
```

**Expected output:**

```text
Invalid port
```

### 6. MLOps: quality threshold

A metric threshold is only one part of a real model evaluation.

```python
score = 0.82
minimum = 0.85
if score >= minimum:
    print("Model meets demo threshold")
else:
    print("Model needs review")
```

**Expected output:**

```text
Model needs review
```

## Best practices and common mistakes

- Keep both branches focused.
- Use positive conditions where clear.
- Do not report that a resource is created unless an actual API operation succeeds.

## Practice exercises

- [ ] Check if a server is running.
- [ ] Print whether a port is valid.
- [ ] Reject an unsupported EC2 type in a local CLI.

## Run

```bash
python3 02-Examples/02_if_else_statement.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
