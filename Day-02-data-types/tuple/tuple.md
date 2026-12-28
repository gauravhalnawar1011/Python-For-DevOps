# Tuples (`tuple`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A tuple is an ordered, immutable sequence. The comma creates a tuple; parentheses usually improve readability. A tuple may contain mutable members.

**Types / module:** `tuple`

[Back to course index](../README.md) · [Run the examples](tuple_examples.py)

## 1. Creation and single item

A single-element tuple needs a trailing comma.

```python
regions = ("ap-south-1", "us-east-1")
single = ("ap-south-1",)
print(regions, type(single), type(("ap-south-1")))
```

**Expected output:**

```text
('ap-south-1', 'us-east-1') <class 'tuple'> <class 'str'>
```

## 2. Access and methods

A tuple cannot have its element references reassigned.

```python
ports = (22, 80, 443, 80)
print(ports[0], ports[-1], ports[1:3])
print(ports.count(80), ports.index(443))
```

**Expected output:**

```text
22 80 (80, 443)
2 2
```

## 3. Unpacking

The number of unpacked values must match, unless starred unpacking is used.

```python
endpoint = ("web01", 8080)
host, port = endpoint
print(f"{host}:{port}")
```

**Expected output:**

```text
web01:8080
```

## 4. Mutable members

The contained list can change even though the tuple cannot.

```python
record = ("web01", ["healthy"])
record[1].append("checked")
print(record)
```

**Expected output:**

```text
('web01', ['healthy', 'checked'])
```

## 5. DevOps: dictionary keys

Tuple keys require every member to be hashable.

```python
inventory = {("ap-south-1", "web01"): "running"}
print(inventory[("ap-south-1", "web01")])
```

**Expected output:**

```text
running
```

## 6. MLOps: shape representation

Use tuples for fixed-size records where their meaning is clear.

```python
shape = (1000, 12)
rows, features = shape
print(rows, features)
```

**Expected output:**

```text
1000 12
```

## Best practices

- Use tuples for fixed collections; use named fields or dataclasses for complex records.
- Do not assume a tuple makes nested objects immutable.
- Remember the single-item comma.

## Practice exercises

- [ ] Unpack a region and availability zone pair.
- [ ] Create a tuple of ports and check membership.
- [ ] Use a tuple of region and instance ID as a dictionary key.

## Run this lesson

From the course root:

```bash
python3 tuple/tuple_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#tuples)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python data structures tutorial](https://docs.python.org/3.13/tutorial/datastructures.html)
