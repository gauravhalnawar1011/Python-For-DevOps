# Regular expressions (bonus)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

Regex is a text-processing technique, not a data type. The standard-library re module uses patterns for searching, matching and transforming text. Raw string literals simplify most backslash patterns.

**Types / module:** `re`

[Back to course index](../README.md) · [Run the examples](regex_examples.py)

## Pattern quick reference

| Symbol | Meaning |
| --- | --- |
| `.` | Any character except newline by default |
| `*` | Zero or more |
| `+` | One or more |
| `?` | Zero or one |
| `[abc]` | One of a, b, c |
| `\d` | Decimal digit |
| `{3}` | Exactly three repetitions |
| `^` | Start |
| `$` | End (or before a final newline) |
| `\|` | Alternation |

## 1. Search and match

search looks anywhere; match only checks the start.

```python
import re
text = "The quick brown fox"
match = re.search(r"brown", text)
print(match.group() if match else "Not found")
print(bool(re.match(r"quick", text)))
print(bool(re.match(r"The", text)))
```

**Expected output:**

```text
brown
False
True
```

## 2. Full match and character classes

fullmatch checks the entire string.

```python
import re
print(bool(re.fullmatch(r"web[0-9]+", "web01")))
print(bool(re.fullmatch(r"web[0-9]+", "web01-extra")))
```

**Expected output:**

```text
True
False
```

## 3. Find all and groups

A capture group changes what findall returns.

```python
import re
log = "HTTP 503; HTTP 200; HTTP 500"
print(re.findall(r"HTTP ([0-9]{3})", log))
```

**Expected output:**

```text
['503', '200', '500']
```

## 4. Substitution and splitting

Use plain str.replace or split for fixed literal operations.

```python
import re
print(re.sub(r"brown", "red", "brown fox, brown dog"))
print(re.split(r"[,;]", "apple,banana;orange,grape"))
```

**Expected output:**

```text
red fox, red dog
['apple', 'banana', 'orange', 'grape']
```

## 5. Anchors and flags

MULTILINE changes how ^ and $ handle line boundaries.

```python
import re
logs = "INFO Start\nERROR Failure\nINFO Retry"
print(re.findall(r"^ERROR.*$", logs, re.MULTILINE))
print(bool(re.search(r"error", "ERROR", re.IGNORECASE)))
```

**Expected output:**

```text
['ERROR Failure']
True
```

## 6. DevOps: extract and validate IPv4 addresses

The regex identifies candidates; ipaddress validates them.

```python
import re
import ipaddress
log = "peer=10.0.1.20 bad=999.1.1.1"
for candidate in re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", log):
    try:
        print(ipaddress.IPv4Address(candidate))
    except ValueError:
        print("Invalid:", candidate)
```

**Expected output:**

```text
10.0.1.20
Invalid: 999.1.1.1
```

## 7. DevOps: compile log pattern

Compile patterns that are reused for readability and repeated matching.

```python
import re
pattern = re.compile(r"^(INFO|ERROR) (.+)$")
match = pattern.fullmatch("ERROR Service unavailable")
if match:
    print(match.group(1), match.group(2))
```

**Expected output:**

```text
ERROR Service unavailable
```

## Best practices

- Prefer literal string methods when a pattern is unnecessary.
- Use raw strings for regex patterns and handle None before calling group().
- Avoid complex unbounded patterns on untrusted text; use dedicated parsers for structured formats.

## Practice exercises

- [ ] Extract status codes from log messages.
- [ ] Select ERROR lines from a multiline log.
- [ ] Check a hostname pattern using fullmatch.

## Run this lesson

From the course root:

```bash
python3 regex/regex_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/re.html)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
