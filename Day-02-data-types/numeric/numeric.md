# Numeric types (`int`, `float`, `complex`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

Integers represent whole numbers, floats represent approximate real numbers, and complex values have real and imaginary components. Python integers have arbitrary precision subject to available memory. Numeric objects are immutable.

**Types / module:** `int, float, complex`

[Back to course index](../README.md) · [Run the examples](numeric_examples.py)

## 1. Creating numbers

Use j for the imaginary part.

```python
count = 10
cpu = 75.5
value = 2 + 3j
print(type(count), type(cpu), type(value))
print(value.real, value.imag)
```

**Expected output:**

```text
<class 'int'> <class 'float'> <class 'complex'>
2.0 3.0
```

## 2. Arithmetic

/ produces a float for ordinary integer division.

```python
a = 5.0
b = 2.5
print(a + b, a - b, a * b, a / b)
print(2 ** 3)
```

**Expected output:**

```text
7.5 2.5 12.5 2.0
8
```

## 3. Floor division and remainder

// rounds downward, not toward zero.

```python
print(10 // 3, 10 % 3)
print(-10 // 3)
print(divmod(17, 5))
```

**Expected output:**

```text
3 1
-4
(3, 2)
```

## 4. Built-in functions

round() uses nearest-even behavior for exact ties; binary floats can affect apparent ties.

```python
print(abs(-7))
print(round(3.14159265359, 2))
print(min(10, 20), max(10, 20))
print(sum([10, 20, 30]))
```

**Expected output:**

```text
7
3.14
10 20
60
```

## 5. Conversion

int() truncates a float toward zero. Invalid numeric text raises ValueError.

```python
print(int("8080"))
print(float("75.5"))
print(int(5.9))
print(complex(2, 3))
```

**Expected output:**

```text
8080
75.5
5
(2+3j)
```

## 6. Floating-point precision

Use isclose() for tolerant float comparisons.

```python
import math
print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
print(math.sqrt(64))
```

**Expected output:**

```text
0.30000000000000004
True
8.0
```

## 7. Exact decimal arithmetic

Decimal is a standard-library type, not a built-in type. Construct from strings for exact decimal inputs.

```python
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))
```

**Expected output:**

```text
0.3
```

## 8. DevOps: disk utilization

Check that the total is positive in production.

```python
total_gib = 100
used_gib = 73.5
print(f"Disk usage: {used_gib / total_gib * 100:.2f}%")
```

**Expected output:**

```text
Disk usage: 73.50%
```

## 9. DevOps: estimated instance cost

Illustrative rate; excludes taxes, storage, data transfer and other charges.

```python
from decimal import Decimal
rate = Decimal("0.12")
print(f"Daily compute estimate: USD {rate * 3 * 24:.2f}")
```

**Expected output:**

```text
Daily compute estimate: USD 8.64
```

## Best practices

- Use / rather than // when fractional results matter.
- Validate input and guard against division by zero.
- Choose Decimal for exact decimal accounting and isclose() for approximate float comparisons.

## Practice exercises

- [ ] Calculate memory utilization from used and total GiB.
- [ ] Calculate daily and monthly compute estimates using an illustrative rate.
- [ ] Convert a string port to int and check whether it falls between 1 and 65535.

## Run this lesson

From the course root:

```bash
python3 numeric/numeric_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#numeric-types-int-float-complex)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Floating-point arithmetic](https://docs.python.org/3.13/tutorial/floatingpoint.html)
- [Decimal arithmetic](https://docs.python.org/3.13/library/decimal.html)
