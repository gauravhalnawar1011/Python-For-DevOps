# Identity Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/05_identity_operators.py)

## 1. Introduction

Identity operators test whether references denote the same object. Identity is different from value equality. Do not infer identity from displayed values, memory addresses or implementation-specific interning.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `is` | Same object | `alias is original` | Depends on references |
| `is not` | Different objects | `copy is not original` | Depends on references |

## 3. Practical examples

### 3.1 Identity and equality

Two separately created lists can contain equal values without being the same object.

```python
original = [1, 2, 3]
alias = original
copy = [1, 2, 3]

print(alias is original)
print(copy is original)
print(copy == original)
print(copy is not original)
```

**Expected output:**

```text
True
False
True
True
```

### 3.2 Mutable aliases

An alias can mutate the shared object.

```python
servers = ["web01"]
alias = servers
alias.append("db01")
print(servers)
print(alias is servers)
```

**Expected output:**

```text
['web01', 'db01']
True
```

### 3.3 Copy a list

A shallow copy creates a distinct list but may share nested objects.

```python
servers = ["web01"]
snapshot = servers.copy()
snapshot.append("db01")

print(servers)
print(snapshot)
print(snapshot is servers)
```

**Expected output:**

```text
['web01']
['web01', 'db01']
False
```

### 3.4 None checks

None is a singleton; use is None and is not None.

```python
public_ip = None

if public_ip is None:
    print("No public IP assigned")

print(public_ip is not None)
```

**Expected output:**

```text
No public IP assigned
False
```

### 3.5 DevOps: distinguish missing configuration

Zero is an explicit value, not None.

```python
retry_count = 0
if retry_count is None:
    print("Use default retries")
else:
    print(f"Retries configured: {retry_count}")
```

**Expected output:**

```text
Retries configured: 0
```

### 3.6 Objects with different values

Identity and equality answer different questions, even when both happen to differ.

```python
first = ["dev"]
second = ["prod"]
print(first is not second)
print(first != second)
```

**Expected output:**

```text
True
True
```

## 4. Best practices and common mistakes

- Use == for strings, numbers and other value comparisons.
- Do not teach is with small integer or string literals: implementation optimizations may reuse objects.
- id() identifies an object during its lifetime; values can be reused after objects are destroyed.

## 5. Practice exercises

- [ ] Compare a list, its alias and its shallow copy.
- [ ] Demonstrate how a mutation affects an alias.
- [ ] Check whether an optional IP is None.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/05_identity_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#identity-comparisons)
- [Python reference 2](https://peps.python.org/pep-0008/#programming-recommendations)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
