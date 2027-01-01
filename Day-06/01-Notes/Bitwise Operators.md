# Bitwise Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/07_bitwise_operators.py)

## 1. Introduction

Bitwise operators manipulate the bits of integers. Binary notation uses the 0b prefix. Python integers have arbitrary precision; for bitwise operations on negative integers, results behave as though sign bits extend indefinitely.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `&` | AND: bits set in both | `5 & 3` | `1` |
| `\|` | OR: bits set in either | `5 \| 3` | `7` |
| `^` | XOR: bits set in exactly one | `5 ^ 3` | `6` |
| `~` | Invert bits | `~5` | `-6` |
| `<<` | Left shift | `5 << 1` | `10` |
| `>>` | Right shift | `5 >> 1` | `2` |

## 3. Practical examples

### 3.1 Binary representation

AND yields 0001, OR 0111 and XOR 0110.

```python
a = 5
b = 3
print(f"{a:04b}")
print(f"{b:04b}")
print(f"{a & b:04b}")
print(f"{a | b:04b}")
print(f"{a ^ b:04b}")
```

**Expected output:**

```text
0101
0011
0001
0111
0110
```

### 3.2 Bitwise NOT and masking

~x equals -x - 1. Mask with 0b1111 when you need a four-bit display.

```python
print(~5)
print(f"{(~5) & 0b1111:04b}")
```

**Expected output:**

```text
-6
1010
```

### 3.3 Shifting

Left shift by n multiplies by 2**n; right shift corresponds to floor division by 2**n. Negative shift counts are invalid.

```python
print(5 << 1)
print(5 >> 1)
print(-5 >> 1)
```

**Expected output:**

```text
10
2
-3
```

### 3.4 Flags

OR enables a bit, AND with the inverse clears it, XOR toggles it.

```python
READ = 0b001
WRITE = 0b010
EXECUTE = 0b100
permissions = READ | WRITE

print(bool(permissions & READ))
print(bool(permissions & EXECUTE))
permissions |= EXECUTE
permissions &= ~WRITE
print(f"{permissions:03b}")
```

**Expected output:**

```text
True
False
101
```

### 3.5 DevOps: inspect a Unix-style permission mask

This examines a supplied octal mask, not a real filesystem or effective access decision. ACLs and other policies may matter.

```python
import stat

mode = 0o640
print(bool(mode & stat.S_IRUSR))
print(bool(mode & stat.S_IWUSR))
print(bool(mode & stat.S_IXUSR))
print(bool(mode & stat.S_IRGRP))
```

**Expected output:**

```text
True
True
False
True
```

### 3.6 Distinguish logical and bitwise

Bitwise operators combine integer bits; logical operators use truthiness and short-circuit.

```python
print(5 & 3)
print(5 and 3)
print(5 | 3)
print(5 or 3)
```

**Expected output:**

```text
1
3
7
5
```

### 3.7 DevOps: IP network mask concept

Use ipaddress for real network parsing and validation rather than manually implementing subnet logic.

```python
import ipaddress

address = ipaddress.IPv4Address("192.168.1.42")
mask = ipaddress.IPv4Address("255.255.255.0")
network = int(address) & int(mask)
print(ipaddress.IPv4Address(network))
print(ipaddress.ip_network("192.168.1.42/24", strict=False))
```

**Expected output:**

```text
192.168.1.0
192.168.1.0/24
```

## 4. Best practices and common mistakes

- Bitwise operators are not limited to positive integers; be careful with negative values and fixed-width representations.
- Use meaningful named bit masks and explicit parentheses.
- For beginner DevOps students, bitwise operators are useful but lower priority than arithmetic, comparisons and logical operators.

## 5. Practice exercises

- [ ] Calculate 5 & 3, 5 | 3 and 5 ^ 3 in binary.
- [ ] Toggle a feature bit with XOR.
- [ ] Use ipaddress to calculate a /24 network address.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/07_bitwise_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/library/stdtypes.html#bitwise-operations-on-integer-types)
- [Python reference 2](https://docs.python.org/3.13/reference/expressions.html#shifting-operations)
- [Python reference 3](https://docs.python.org/3.13/library/stat.html)
- [Python reference 4](https://docs.python.org/3.13/library/ipaddress.html)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
