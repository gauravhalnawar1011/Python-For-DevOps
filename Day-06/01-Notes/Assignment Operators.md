# Assignment Operators in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/02_assignment_operators.py)

## 1. Introduction

Assignment binds a name to an object. Augmented assignments combine an operation with assignment. Technically, ordinary assignment is a statement rather than an expression in Python.

## 2. Quick reference

| Operator | Meaning | Example | Result / note |
| --- | --- | --- | --- |
| `=` | Assignment | `count = 10` | `10` |
| `+=` | Addition assignment | `count += 5` | `15` |
| `-=` | Subtraction assignment | `count -= 3` | `7` |
| `*=` | Multiplication assignment | `count *= 2` | `20` |
| `/=` | True division assignment | `count /= 2` | `5.0` |
| `//=` | Floor division assignment | `count //= 3` | `3` |
| `%=` | Remainder assignment | `count %= 3` | `1` |
| `**=` | Exponent assignment | `count **= 2` | `100` |
| `&=`, `\|=`, `^=` | Bitwise augmented assignment | `count &= 3` | `2` |
| `<<=`, `>>=` | Shift assignment | `count <<= 1` | `20` |
| `@=` | Matrix multiplication assignment (supported types) | `A @= B` | Depends on types |
| `:=` | Assignment expression | `(count := 5)` | `5` |

## 3. Practical examples

### 3.1 Basic and augmented assignment

For an ordinary numeric variable, += updates its binding to the addition result.

```python
total = 10
total += 5
total -= 3
total *= 2
total /= 4
print("Final total:", total)
```

**Expected output:**

```text
Final total: 6.0
```

### 3.2 Independent arithmetic updates

The operator changes the value assigned to the name.

```python
count = 10
count //= 3
print(count)
count = 10
count %= 3
print(count)
count = 10
count **= 2
print(count)
```

**Expected output:**

```text
3
1
100
```

### 3.3 Bitwise and shift assignment

Bit flags are integers; combine and clear bits intentionally.

```python
flags = 0b0101
flags |= 0b0010
print(bin(flags))
flags &= 0b0110
print(bin(flags))
flags ^= 0b0010
print(bin(flags))
flags <<= 1
print(bin(flags))
flags >>= 1
print(bin(flags))
```

**Expected output:**

```text
0b111
0b110
0b100
0b1000
0b100
```

### 3.4 Multiple assignment and unpacking

Unpacking is useful for fixed-size records.

```python
region, environment = "ap-south-1", "dev"
primary, secondary = "web01", "web02"
primary, secondary = secondary, primary
print(region, environment)
print(primary, secondary)
```

**Expected output:**

```text
ap-south-1 dev
web02 web01
```

### 3.5 Mutability and aliasing

For lists, += usually mutates the original list; + builds a new list. Aliases may observe mutation. Augmented assignment is not always equivalent to a = a + b.

```python
servers = ["web01"]
alias = servers
servers += ["web02"]
print(alias)
servers = servers + ["db01"]
print(alias)
print(servers)
```

**Expected output:**

```text
['web01', 'web02']
['web01', 'web02']
['web01', 'web02', 'db01']
```

### 3.6 Assignment expression (optional)

The walrus operator binds and returns a value. Use it only when it improves readability; use = for normal assignments.

```python
if (name_length := len("web01")) > 3:
    print(name_length)
```

**Expected output:**

```text
5
```

### 3.7 DevOps: retry counter

Python does not have ++ or -- increment/decrement operators; use += 1 or -= 1.

```python
attempts = 0
MAX_ATTEMPTS = 3

for _ in range(MAX_ATTEMPTS):
    attempts += 1
    print(f"Attempt {attempts}")
```

**Expected output:**

```text
Attempt 1
Attempt 2
Attempt 3
```

### 3.8 DevOps: accumulate deployment totals

Use clear counter names, avoid shared mutable global state in concurrent workflows.

```python
successful = 0
failed = 0

for status in ["success", "failed", "success"]:
    if status == "success":
        successful += 1
    else:
        failed += 1

print(successful, failed)
```

**Expected output:**

```text
2 1
```

## 4. Best practices and common mistakes

- In the table, reset count to 10 before each example unless using = or :=.
- Assignment (=) is different from equality (==).
- Use four spaces per indentation level, meaningful names, and explicit configuration updates.
- A target in an augmented assignment is evaluated once; in-place behavior is type-dependent.

## 5. Practice exercises

- [ ] Track total instances after adding and removing nodes.
- [ ] Show the difference between aliasing and copying a list.
- [ ] Use a counter to count failed checks.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/02_assignment_operators.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/simple_stmts.html#assignment-statements)
- [Python reference 2](https://docs.python.org/3.13/reference/simple_stmts.html#augmented-assignment-statements)
- [Python reference 3](https://docs.python.org/3.13/reference/expressions.html#assignment-expressions)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
