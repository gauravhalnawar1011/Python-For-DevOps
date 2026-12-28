# Booleans (`bool`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

Booleans express true or false conditions. Python also evaluates truthiness for other types. bool is a subclass of int, but use it for logical intent.

**Types / module:** `bool`

[Back to course index](../README.md) · [Run the examples](boolean_examples.py)

## 1. Boolean values and comparisons

True and False are case-sensitive keywords.

```python
is_running = True
print(is_running, type(is_running))
print(75 > 90, 443 == 443, 80 != 443)
```

**Expected output:**

```text
True <class 'bool'>
False True True
```

## 2. Truthiness

Non-empty strings are truthy, including the string 'False'.

```python
print(bool(0), bool(1), bool(""))
print(bool([]), bool({}), bool(None))
print(bool("False"))
```

**Expected output:**

```text
False True False
False False False
True
```

## 3. Logical operators

and and or short-circuit and may return operands rather than bool values.

```python
healthy = True
maintenance = False
print(healthy and not maintenance)
print(healthy or maintenance)
```

**Expected output:**

```text
True
True
```

## 4. All and any

all of an empty iterable is True; any of an empty iterable is False.

```python
checks = [True, True, False]
print(all(checks), any(checks))
print(all([]), any([]))
```

**Expected output:**

```text
False True
True False
```

## 5. DevOps: parse environment flags

For production configuration, reject unexpected flag values rather than silently converting them.

```python
flag = "TRUE"
enabled = flag.strip().lower() in {"true", "1", "yes"}
print(enabled)
```

**Expected output:**

```text
True
```

## 6. DevOps: readiness check

Thresholds are illustrative, not operational recommendations.

```python
cpu = 45
disk = 70
ready = cpu < 80 and disk < 85
print("Ready:", ready)
```

**Expected output:**

```text
Ready: True
```

## Best practices

- Use if enabled rather than if enabled == True.
- Do not parse configuration flags with bool(raw_string).
- Use parentheses for clarity in complex conditions.

## Practice exercises

- [ ] Check whether every application health check passed.
- [ ] Parse a false string flag correctly.
- [ ] Combine two resource utilization checks.

## Run this lesson

From the course root:

```bash
python3 boolean/boolean_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#boolean-type-bool)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
