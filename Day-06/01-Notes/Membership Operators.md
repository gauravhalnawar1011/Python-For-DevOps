# Membership Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/06_membership_operators.py)

## 1. Introduction

Membership operators determine whether an object is a member of a container or iterable. Exact behavior depends on the right-hand type: strings search substrings and dictionaries search keys by default.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `in` | Membership test | `80 in [80, 443]` | `True` |
| `not in` | Negated membership | `22 not in {80, 443}` | `True` |

## 3. Practical examples

### 3.1 Lists and tuples

Membership compares candidates using the container's membership behavior.

```python
fruits = ["apple", "banana", "cherry"]
colors = ("red", "green", "blue")
print("banana" in fruits)
print("yellow" not in colors)
```

**Expected output:**

```text
True
True
```

### 3.2 String substring search

The search is case-sensitive unless you normalize text.

```python
log = "ERROR: connection failed"
print("ERROR" in log)
print("error" in log)
print("error" in log.lower())
```

**Expected output:**

```text
True
False
True
```

### 3.3 Dictionary keys, values and items

By default, dictionary membership tests keys.

```python
server = {"name": "web01", "port": 443}
print("name" in server)
print("web01" in server)
print("web01" in server.values())
print(("port", 443) in server.items())
```

**Expected output:**

```text
True
False
True
True
```

### 3.4 Sets and ranges

Sets are a useful choice for repeated membership checks of hashable values.

```python
allowed_ports = {80, 443}
print(443 in allowed_ports)
print(22 not in allowed_ports)
print(8005 in range(8000, 8010))
```

**Expected output:**

```text
True
True
True
```

### 3.5 DevOps: environment allowlist

An allowlist checks accepted values; it does not establish authorization.

```python
environment = "staging"
allowed = {"dev", "staging", "production"}
print(environment in allowed)
```

**Expected output:**

```text
True
```

### 3.6 DevOps: log status filter

A substring filter is simple, but structured logs require appropriate parsing.

```python
logs = ["INFO started", "ERROR failed", "INFO retry"]
errors = [line for line in logs if "ERROR" in line]
print(errors)
```

**Expected output:**

```text
['ERROR failed']
```

### 3.7 Iterator consumption

Membership on an iterator may consume values while searching.

```python
items = iter([1, 2, 3])
print(2 in items)
print(list(items))
```

**Expected output:**

```text
True
[3]
```

## 4. Best practices and common mistakes

- Use not in rather than not (value in container) for clarity.
- Use sets for repeated membership checks when order and duplicates are not required.
- Check dict keys, values or items intentionally.

## 5. Practice exercises

- [ ] Validate a user-supplied environment with an allowlist.
- [ ] Find a port absent from a required list.
- [ ] Filter log lines containing WARNING.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/06_membership_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#membership-test-operations)
- [Python reference 2](https://docs.python.org/3.13/tutorial/datastructures.html)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
