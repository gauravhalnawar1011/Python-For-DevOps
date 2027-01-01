# Logical Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/04_logical_operators.py)

## 1. Introduction

Logical operators combine conditions and inspect truth values. `and` and `or` short-circuit and return an operand, not necessarily a bool; `not` returns a bool.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `and` | Evaluate right only if left is truthy | `True and False` | `False` |
| `or` | Evaluate right only if left is falsy | `True or False` | `True` |
| `not` | Invert truthiness | `not True` | `False` |

## 3. Practical examples

### 3.1 Boolean operations

With Boolean operands, and and or return Boolean values.

```python
x = True
y = False
print(x and y)
print(x or y)
print(not x)
print(not y)
```

**Expected output:**

```text
False
True
False
True
```

### 3.2 Truth table

The last two columns show AND and OR.

```python
for a in (False, True):
    for b in (False, True):
        print(a, b, a and b, a or b)
```

**Expected output:**

```text
False False False False
False True False True
True False False True
True True True True
```

### 3.3 Truthiness

A nonempty string, even 'False', is truthy.

```python
print(bool(0), bool([]), bool(None), bool(""))
print(bool("False"))
print("web01" and "ready")
print("" or "default")
```

**Expected output:**

```text
False False False False
True
ready
default
```

### 3.4 Short-circuit evaluation

The unneeded right operand is skipped, avoiding division by zero.

```python
total = 0
used = 10
print(total != 0 and used / total > 0.8)
print(True or (1 / 0 > 0))
```

**Expected output:**

```text
False
True
```

### 3.5 DevOps: deployment readiness

Use explicit gates; a real deployment also requires authorization and suitable policy checks.

```python
tests_passed = True
image_scanned = True
maintenance_mode = False

ready = tests_passed and image_scanned and not maintenance_mode
print(f"Ready: {ready}")
```

**Expected output:**

```text
Ready: True
```

### 3.6 Any and all

any and all are built-in functions. An empty all is True; ensure a result set is not empty when required.

```python
checks = [True, False, True]
print(any(checks))
print(all(checks))
print(all([]), any([]))
```

**Expected output:**

```text
True
False
True False
```

### 3.7 None versus falsy values

or applies a fallback for any falsy value; use an explicit None check if zero is valid.

```python
timeout = 0
default_timeout = 30

print(timeout or default_timeout)
print(default_timeout if timeout is None else timeout)
```

**Expected output:**

```text
30
0
```

## 4. Best practices and common mistakes

- Use parentheses for mixed and/or conditions when readability improves.
- Do not use bitwise & and | as drop-in replacements for Boolean short-circuit operators.
- Parse environment flags explicitly instead of bool('false').

## 5. Practice exercises

- [ ] Require both tests and security scan to pass.
- [ ] Return False when a service is in maintenance mode.
- [ ] Write an explicit check for all healthy servers, rejecting an empty inventory.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/04_logical_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#boolean-operations)
- [Python reference 2](https://docs.python.org/3.13/library/stdtypes.html#truth-value-testing)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
