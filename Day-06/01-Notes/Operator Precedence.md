# Operator Precedence in Python

> Day 06 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/08_operator_precedence.py)

## 1. Introduction

Precedence determines how an expression is grouped. Higher-precedence operators bind more tightly. Associativity determines grouping when operators share a precedence level. Evaluation order and short-circuiting are related but separate concepts.

## 2. Quick reference

| Expression / operator | Category | Example | Grouping / note |
| --- | --- | --- | --- |
| Calls, indexing, attributes, parenthesized expressions | Primary expressions | `obj.attr`, `f(x)` | Highest among these |
| `await` | Await expression | `await coro()` | Advanced |
| `**` | Exponentiation | `2 ** 3 ** 2` | Right-associative |
| `+x`, `-x`, `~x` | Unary operators | `-x` | See power exception |
| `*`, `@`, `/`, `//`, `%` | Multiplicative | `3 * 2` | Left-to-right grouping |
| `+`, `-` | Additive | `5 + 3` | Left-to-right grouping |
| `<<`, `>>` | Shifts | `5 << 1` | Left-to-right grouping |
| `&` | Bitwise AND | `a & b` |  |
| `^` | Bitwise XOR | `a ^ b` |  |
| `\|` | Bitwise OR | `a \| b` |  |
| `<`, `<=`, `>`, `>=`, `==`, `!=`, `is`, `is not`, `in`, `not in` | Comparisons | `1 <= x <= 10` | May chain |
| `not` | Boolean NOT | `not x` |  |
| `and` | Boolean AND | `a and b` | Short-circuit |
| `or` | Boolean OR | `a or b` | Short-circuit |
| `if ... else` | Conditional expression | `a if test else b` | Right-associative |
| `lambda` | Lambda expression | `lambda x: x` | Advanced |
| `:=` | Assignment expression | `(n := 3)` | Lowest in this table |

## 3. Practical examples

### 3.1 Arithmetic precedence

Multiplication binds before addition.

```python
print(5 + 3 * 2)
print((5 + 3) * 2)
```

**Expected output:**

```text
11
16
```

### 3.2 Associativity

Division groups left-to-right; exponentiation groups right-to-left.

```python
print(20 / 5 / 2)
print(2 ** 3 ** 2)
print((2 ** 3) ** 2)
```

**Expected output:**

```text
2.0
512
64
```

### 3.3 Unary minus and powers

Power binds more tightly than unary operators to its left, but allows a unary expression on its right.

```python
print(-2 ** 2)
print((-2) ** 2)
print(2 ** -2)
```

**Expected output:**

```text
-4
4
0.25
```

### 3.4 Boolean precedence

not binds before and, which binds before or. Parentheses are useful when intent is unclear.

```python
print(True or False and False)
print((True or False) and False)
print(not False and True)
```

**Expected output:**

```text
True
False
True
```

### 3.5 Comparison chaining

Chained comparisons test adjacent operands; the middle expression is evaluated once in the chained form.

```python
port = 443
print(1 <= port <= 65535)
print(1 <= port and port <= 65535)
```

**Expected output:**

```text
True
True
```

### 3.6 Conditional expressions

Only the selected branch of a conditional expression is evaluated.

```python
healthy = True
status = "ready" if healthy else "not-ready"
print(status)
```

**Expected output:**

```text
ready
```

### 3.7 DevOps: explicit deployment condition

The first expression passes even when tests fail; the second does not. Make mandatory gates explicit.

```python
tests = False
approved = False
emergency = True

print(tests and approved or emergency)
print(tests and (approved or emergency))
```

**Expected output:**

```text
True
False
```

### 3.8 DevOps: bit mask comparison

Parentheses clarify the mask check even when precedence would yield the same grouping.

```python
flags = 0b011
required = 0b001
print((flags & required) == required)
```

**Expected output:**

```text
True
```

## 4. Best practices and common mistakes

- Table is ordered from higher to lower precedence and is a teaching summary, not the complete grammar; see the official reference.
- Assignment = and augmented assignment are statements, not entries in the expression precedence table.
- For safety-critical or deployment logic, prefer clarity over clever dense expressions. Use intermediate named conditions.

## 5. Practice exercises

- [ ] Predict 2 + 3 * 4 and (2 + 3) * 4.
- [ ] Predict 2 ** 3 ** 2.
- [ ] Compare deployment conditions with different parentheses using tests=False and emergency=True.

## 6. Run the complete lesson

From the Day-06 directory:

```bash
python3 02-Examples/08_operator_precedence.py
```

## Official documentation

- [Python reference 1](https://docs.python.org/3.13/reference/expressions.html#operator-precedence)
- [Python reference 2](https://docs.python.org/3.13/reference/expressions.html#evaluation-order)
- [PEP 8 coding conventions](https://peps.python.org/pep-0008/)
