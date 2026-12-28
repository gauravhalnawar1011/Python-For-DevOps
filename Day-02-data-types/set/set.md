# Sets (`set`, `frozenset`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

Sets hold distinct hashable elements. They are unordered; do not depend on their iteration order. set is mutable and frozenset is immutable.

**Types / module:** `set, frozenset`

[Back to course index](../README.md) · [Run the examples](set_examples.py)

## 1. Creation and duplicates

{} creates a dictionary; use set() for an empty set.

```python
ports = {22, 80, 443, 80}
print(sorted(ports))
print(type(set()), type({}))
```

**Expected output:**

```text
[22, 80, 443]
<class 'set'> <class 'dict'>
```

## 2. Mutation

discard ignores absent elements; remove raises KeyError.

```python
ports = {22, 80}
ports.add(443)
ports.update([8080, 8443])
ports.discard(9999)
ports.remove(22)
print(sorted(ports))
```

**Expected output:**

```text
[80, 443, 8080, 8443]
```

## 3. Set algebra

Union, intersection, difference and symmetric difference solve comparison problems.

```python
required = {22, 80, 443}
actual = {22, 443, 8080}
print(sorted(required | actual))
print(sorted(required & actual))
print(sorted(required - actual))
print(sorted(required ^ actual))
```

**Expected output:**

```text
[22, 80, 443, 8080]
[22, 443]
[80]
[80, 8080]
```

## 4. Membership and subset

Set membership is typically efficient for hashable values.

```python
allowed = {22, 80, 443}
requested = {80, 443}
print(443 in allowed)
print(requested.issubset(allowed))
print(requested.isdisjoint({8080}))
```

**Expected output:**

```text
True
True
True
```

## 5. Frozen set

A frozenset can be used as a dictionary key.

```python
required = frozenset([22, 443])
policies = {required: "standard"}
print(policies[required])
```

**Expected output:**

```text
standard
```

## 6. DevOps: compare desired and actual ports

The example compares supplied values; it does not scan a network.

```python
desired = {80, 443}
observed = {22, 80}
print("Missing:", sorted(desired - observed))
print("Unexpected:", sorted(observed - desired))
```

**Expected output:**

```text
Missing: [443]
Unexpected: [22]
```

## Best practices

- Use sorted() only for deterministic display, not to imply that sets are ordered.
- Use dict.fromkeys when deduplicating while preserving original order.
- Use frozenset for immutable policies or hashable set keys.

## Practice exercises

- [ ] Find servers missing from a deployment.
- [ ] Remove duplicate regions from input.
- [ ] Compare required and actual IAM policy names.

## Run this lesson

From the course root:

```bash
python3 set/set_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#set-types-set-frozenset)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python data structures tutorial](https://docs.python.org/3.13/tutorial/datastructures.html)
