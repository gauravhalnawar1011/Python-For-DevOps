# Arithmetic Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/01_arithmetic_operators.py)

## 1. Introduction

Arithmetic operators compute numeric results. An operand is a value or expression used by an operator. In `10 + 5`, the operands are 10 and 5, and `+` is the operator. The exact behavior can depend on operand types.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `+` | Addition | `10 + 5` | `15` |
| `-` | Subtraction | `10 - 5` | `5` |
| `*` | Multiplication | `10 * 5` | `50` |
| `/` | True division | `10 / 5` | `2.0` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Remainder | `10 % 3` | `1` |
| `**` | Exponentiation | `2 ** 3` | `8` |
| `+x`, `-x` | Unary positive/negative | `-5` | `-5` |
| `@` | Matrix multiplication (supported operands) | `A @ B` | Depends on types |

## 3. Practical examples

### 3.1 Basic arithmetic

For built-in integers, / produces a float even when the division is exact.

```python
num1 = 10
num2 = 5

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
```

**Expected output:**

```text
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
```

### 3.2 Floor division and modulus

Floor division rounds toward negative infinity. For integers and nonzero b, a == (a // b) * b + a % b.

```python
print(10 // 3)
print(10 % 3)
print(-10 // 3)
print(-10 % 3)
print(divmod(10, 3))
```

**Expected output:**

```text
3
1
-4
2
(3, 1)
```

### 3.3 Exponentiation and unary operators

The ** operator binds more tightly than unary minus on its left. Parentheses communicate the intended calculation.

```python
print(2 ** 3)
print(2 ** -2)
print(-5)
print(+5)
print(-2 ** 2)
print((-2) ** 2)
```

**Expected output:**

```text
8
0.25
-5
5
-4
4
```

### 3.4 Strings and sequences

The same symbols can have different behavior for different types; + concatenates compatible sequences.

```python
print("web" + "-01")
print("=" * 8)
print([1, 2] + [3, 4])
```

**Expected output:**

```text
web-01
========
[1, 2, 3, 4]
```

### 3.5 Zero division and numeric precision

Division, floor division and remainder with a zero divisor fail for ordinary numbers. Binary floats are approximate.

```python
import math

try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")

print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
```

**Expected output:**

```text
Cannot divide by zero
0.30000000000000004
True
```

### 3.6 DevOps: disk utilization

Use / for percentages; // would discard the fractional part.

```python
used_gib = 75
total_gib = 100

if total_gib <= 0:
    raise ValueError("Total capacity must be positive")

usage = used_gib / total_gib * 100
print(f"Disk usage: {usage:.1f}%")
```

**Expected output:**

```text
Disk usage: 75.0%
```

### 3.7 DevOps: calculate instance batches

Use floor division and remainder to distribute work in batches.

```python
instances = 23
batch_size = 5

full_batches = instances // batch_size
remaining = instances % batch_size
total_batches = full_batches + (1 if remaining else 0)

print(full_batches, remaining, total_batches)
```

**Expected output:**

```text
4 3 5
```

### 3.8 MLOps: calculate mean metric

Check that the collection is nonempty before dividing.

```python
scores = [0.81, 0.87, 0.89]
mean = sum(scores) / len(scores)
print(f"Mean score: {mean:.3f}")
```

**Expected output:**

```text
Mean score: 0.857
```

### 3.9 Cost estimation with Decimal

Use Decimal for exact decimal calculations. The example rate is fictional and excludes other charges.

```python
from decimal import Decimal

rate = Decimal("0.12")
hours = Decimal("24")
print(f"Illustrative cost: USD {rate * hours * 3:.2f}")
```

**Expected output:**

```text
Illustrative cost: USD 8.64
```

## 4. Best practices and common mistakes

- Matrix multiplication @ is an arithmetic operator supported by suitable objects, e.g. numerical arrays; built-in int and list do not implement it. NumPy is not required for this course.
- Do not confuse ** (power) with ^ (bitwise XOR).
- Floating-point floor division can be affected by representation error; validate inputs and use Decimal or integer units when exact arithmetic matters.

## 5. Practice exercises

- [ ] Calculate free disk capacity and utilization percentage.
- [ ] Use // and % to split 37 tasks into batches of 8.
- [ ] Calculate the number of bytes in 5 MiB using powers of 1024.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/01_arithmetic_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#binary-arithmetic-operations)
- [Python reference 2](https://docs.python.org/3.13/tutorial/floatingpoint.html)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
