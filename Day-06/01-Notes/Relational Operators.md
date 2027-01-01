# Relational Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/03_relational_operators.py)

## 1. Introduction

Relational or comparison operators compare values. Ordinary built-in numeric and string comparisons produce True or False. Custom objects, including some numerical array types, may return other comparison results.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `==` | Equal | `10 == 5` | `False` |
| `!=` | Not equal | `10 != 5` | `True` |
| `>` | Greater than | `10 > 5` | `True` |
| `<` | Less than | `10 < 5` | `False` |
| `>=` | Greater or equal | `10 >= 5` | `True` |
| `<=` | Less or equal | `10 <= 5` | `False` |

## 3. Practical examples

### 3.1 All comparisons

Use ==, not =, when testing whether values are equal.

```python
a = 10
b = 5

print("a < b:", a < b)
print("a > b:", a > b)
print("a <= b:", a <= b)
print("a >= b:", a >= b)
print("a == b:", a == b)
print("a != b:", a != b)
```

**Expected output:**

```text
a < b: False
a > b: True
a <= b: False
a >= b: True
a == b: False
a != b: True
```

### 3.2 String and numeric comparisons

String comparison is case-sensitive; numeric strings are not automatically converted to numbers.

```python
print("web01" == "WEB01")
print("web01".lower() == "WEB01".lower())
print(10 == 10.0)
print("10" == 10)
```

**Expected output:**

```text
False
True
True
False
```

### 3.3 Chained comparisons

Chaining expresses a range cleanly; middle operands are evaluated once.

```python
port = 443
print(1 <= port <= 65535)
print(0 <= 85 <= 100)
```

**Expected output:**

```text
True
True
```

### 3.4 Incompatible ordering

Python does not order arbitrary unrelated types.

```python
try:
    print("10" < 20)
except TypeError:
    print("Convert input to a compatible numeric type first")

print(int("10") < 20)
```

**Expected output:**

```text
Convert input to a compatible numeric type first
True
```

### 3.5 Float comparisons

Choose appropriate tolerances for real measurements.

```python
import math

print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
```

**Expected output:**

```text
False
True
```

### 3.6 DevOps: CPU threshold

Order overlapping conditions from highest severity downward. Thresholds are illustrative.

```python
cpu_usage = 85

if cpu_usage >= 90:
    print("CRITICAL")
elif cpu_usage >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

**Expected output:**

```text
WARNING
```

### 3.7 MLOps: model promotion gate

Use a suitable metric and representative evaluation dataset; one threshold alone does not establish production readiness.

```python
validation_score = 0.89
minimum_score = 0.85

print(validation_score >= minimum_score)
```

**Expected output:**

```text
True
```

## 4. Best practices and common mistakes

- Use is None for absence, not == None.
- Do not compare semantic versions lexicographically; use a version-aware parser when needed.
- Use clear boundary tests, including equality at the threshold.

## 5. Practice exercises

- [ ] Validate a port in the allowed integer range.
- [ ] Classify memory usage into three alert levels.
- [ ] Compare model score against an illustrative baseline.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/03_relational_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#comparisons)
- [Python reference 2](https://docs.python.org/3.13/library/math.html#math.isclose)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
