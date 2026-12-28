# Ranges (`range`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A range represents an immutable arithmetic sequence of integers without storing every element. The stop value is excluded.

**Types / module:** `range`

[Back to course index](../README.md) · [Run the examples](range_examples.py)

## 1. Basic ranges

range(stop) begins at zero.

```python
print(list(range(5)))
print(list(range(2, 6)))
```

**Expected output:**

```text
[0, 1, 2, 3, 4]
[2, 3, 4, 5]
```

## 2. Step and reverse

A step of zero raises ValueError.

```python
print(list(range(2, 11, 2)))
print(list(range(5, 0, -1)))
```

**Expected output:**

```text
[2, 4, 6, 8, 10]
[5, 4, 3, 2, 1]
```

## 3. Index and membership

Avoid expanding a huge range into a list unnecessarily.

```python
ports = range(8000, 8010)
print(ports[0], ports[-1], len(ports))
print(8005 in ports)
```

**Expected output:**

```text
8000 8009 10
True
```

## 4. DevOps: generate server names

Use range for predictable integer iteration.

```python
for number in range(1, 4):
    print(f"web-{number:02d}")
```

**Expected output:**

```text
web-01
web-02
web-03
```

## Best practices

- Prefer range over manually building integer lists for loops.
- Remember stop is exclusive.
- Use enumerate when iterating over items with indexes.

## Practice exercises

- [ ] Generate node-01 through node-10.
- [ ] Print even ports from 8000 through 8010.
- [ ] Create a countdown from 5 to 1.

## Run this lesson

From the course root:

```bash
python3 range/range_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#ranges)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
