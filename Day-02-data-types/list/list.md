# Lists (`list`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A list is an ordered, mutable collection. It permits duplicates and mixed types; homogeneous elements often make automation easier to validate.

**Types / module:** `list`

[Back to course index](../README.md) · [Run the examples](list_examples.py)

## 1. Creation and access

Indexing outside the list raises IndexError.

```python
servers = ["web01", "db01", "api01"]
print(servers[0], servers[-1], servers[:2])
print(len(servers))
```

**Expected output:**

```text
web01 api01 ['web01', 'db01']
3
```

## 2. Adding items

append adds one object; extend consumes an iterable.

```python
servers = ["web01"]
servers.append("web02")
servers.extend(["db01", "db02"])
servers.insert(1, "api01")
print(servers)
```

**Expected output:**

```text
['web01', 'api01', 'web02', 'db01', 'db02']
```

## 3. Update and removal

remove uses a value; pop uses an index and returns the removed object.

```python
servers = ["web01", "db01", "api01"]
servers[0] = "web02"
servers.remove("db01")
print(servers.pop())
print(servers)
```

**Expected output:**

```text
api01
['web02']
```

## 4. Sorting and reversing

sort and reverse mutate the list and return None.

```python
ports = [443, 22, 80]
print(sorted(ports))
print(ports)
ports.sort(reverse=True)
print(ports)
ports.reverse()
print(ports)
```

**Expected output:**

```text
[22, 80, 443]
[443, 22, 80]
[443, 80, 22]
[22, 80, 443]
```

## 5. Count, index and membership

index finds the first matching position or raises ValueError.

```python
ports = [80, 443, 80]
print(ports.count(80), ports.index(443), 22 in ports)
```

**Expected output:**

```text
2 1 False
```

## 6. Copy versus alias

copy() is shallow; nested objects may still be shared.

```python
servers = ["web01"]
alias = servers
copy = servers.copy()
alias.append("db01")
print(servers, copy)
```

**Expected output:**

```text
['web01', 'db01'] ['web01']
```

## 7. List comprehension

Use simple comprehensions; prefer readable loops for complex logic.

```python
servers = ["dev-web", "prod-api", "prod-db"]
print([server for server in servers if server.startswith("prod")])
```

**Expected output:**

```text
['prod-api', 'prod-db']
```

## 8. MLOps: basic metric summary

For real evaluation, select an appropriate metric and dataset.

```python
scores = [0.81, 0.87, 0.89]
print(f"Mean accuracy: {sum(scores) / len(scores):.2f}")
```

**Expected output:**

```text
Mean accuracy: 0.86
```

## Best practices

- Do not modify a list while iterating over it; create a filtered list.
- Use append vs extend intentionally.
- Avoid naming variables list or sum.

## Practice exercises

- [ ] Remove unhealthy servers without changing the original list.
- [ ] Sort utilization values and print the largest three.
- [ ] Compare copying and aliasing using a nested list.

## Run this lesson

From the course root:

```bash
python3 list/list_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#lists)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python data structures tutorial](https://docs.python.org/3.13/tutorial/datastructures.html)
