# If Elif Else Statement in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/03_if_elif_else.py)

## What and why?

Use if/elif/else to select among several alternatives. Conditions are checked in order; the first truthy condition selects its body, and remaining branches are skipped. The final else is optional.

## Syntax and practical examples

### 1. Multiple conditions

elif means else if; Python does not use the two-word spelling.

```python
x = 10
if x > 15:
    print("x is greater than 15")
elif x > 5:
    print("x is greater than 5 but not greater than 15")
else:
    print("x is not greater than 5")
```

**Expected output:**

```text
x is greater than 5 but not greater than 15
```

### 2. DevOps: CPU severity

Order overlapping thresholds from most severe to least severe. Values are illustrative.

```python
cpu = 85
if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

**Expected output:**

```text
WARNING
```

### 3. Three environments

This exact-value mapping is also a good candidate for match-case.

```python
environment = "staging"
if environment == "dev":
    print("Development")
elif environment == "staging":
    print("Staging")
elif environment == "production":
    print("Production")
else:
    print("Unsupported environment")
```

**Expected output:**

```text
Staging
```

### 4. Why order matters

This outputs WARNING, which is wrong for the intended severity rule. Put >= 90 first.

```python
usage = 95
if usage >= 80:
    print("WARNING")
elif usage >= 90:
    print("CRITICAL")
```

**Expected output:**

```text
WARNING
```

### 5. No fallback

If no condition matches and no else exists, no branch executes.

```python
status = "pending"
if status == "running":
    print("Active")
elif status == "stopped":
    print("Inactive")
print("Status checked")
```

**Expected output:**

```text
Status checked
```

### 6. Separate if vs elif

Use separate if statements for independent checks; use elif for exclusive alternatives.

```python
value = 10
if value > 0:
    print("Positive")
if value > 5:
    print("Greater than five")
if value > 0:
    print("First branch")
elif value > 5:
    print("Second branch")
```

**Expected output:**

```text
Positive
Greater than five
First branch
```

## Best practices and common mistakes

- Place narrow overlapping conditions first.
- Use else for a clear fallback if unknown values need handling.
- Never write a condition that is unreachable due to an earlier broader branch.

## Practice exercises

- [ ] Classify memory usage using three thresholds.
- [ ] Map dev/staging/production to descriptive names.
- [ ] Explain why >=80 before >=90 causes a bug.

## Run

```bash
python3 02-Examples/03_if_elif_else.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
