# Strings (`str`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A string represents Unicode text. It is ordered and immutable. Use quotes for literals; triple quotes support multiple lines. Indexes start at zero; slicing excludes the stop index.

**Types / module:** `str`

[Back to course index](../README.md) · [Run the examples](string_examples.py)

## 1. Creation, indexing and slicing

Negative indexes count from the end.

```python
text = "Python"
print(text[0], text[-1], text[0:3], len(text))
print('DevOps')
print("""Cloud\nAutomation""")
```

**Expected output:**

```text
P n Pyt 6
DevOps
Cloud
Automation
```

## 2. Concatenation and repetition

Prefer join() for combining many strings.

```python
first = "Hello"
second = "World"
print(first + " " + second)
print("-" * 10)
```

**Expected output:**

```text
Hello World
----------
```

## 3. Case and replacement

Methods return new values; the original string remains unchanged.

```python
text = "Python is awesome"
print(text.upper())
print(text.lower())
print(text.replace("awesome", "great"))
print(text)
```

**Expected output:**

```text
PYTHON IS AWESOME
python is awesome
Python is great
Python is awesome
```

## 4. Splitting, joining and stripping

strip() removes surrounding whitespace by default, not internal spaces.

```python
text = "  web01,db01,api01  "
servers = text.strip().split(",")
print(servers)
print(" | ".join(servers))
print("  AWS  ".lstrip())
print("  AWS  ".rstrip())
```

**Expected output:**

```text
['web01', 'db01', 'api01']
web01 | db01 | api01
AWS  
  AWS
```

## 5. Search and membership

find() returns -1 for an absent substring; index() raises ValueError.

```python
log = "ERROR: connection failed"
print("ERROR" in log)
print(log.startswith("ERROR"))
print(log.endswith("failed"))
print(log.find("connection"))
print(log.count("ERROR"))
```

**Expected output:**

```text
True
True
True
7
1
```

## 6. Formatting and escapes

Prefer f-strings for readable formatting.

```python
server = "web01"
port = 8080
print(f"{server}:{port}")
print("{}:{}".format(server, port))
print("%s:%d" % (server, port))
print("Name\tStatus\nweb01\tRunning")
```

**Expected output:**

```text
web01:8080
web01:8080
web01:8080
Name	Status
web01	Running
```

## 7. Character checks

These methods classify Unicode characters; they do not validate every business rule.

```python
print("8080".isdigit())
print("DevOps".isalpha())
print("web01".isalnum())
```

**Expected output:**

```text
True
True
True
```

## 8. DevOps: extract IAM username

Assumes a valid IAM user ARN; validate untrusted input.

```python
arn = "arn:aws:iam::123456789012:user/developers/gaurav"
print(arn.rsplit("/", 1)[-1])
```

**Expected output:**

```text
gaurav
```

## 9. Extract employee first name

Assumes non-empty names with given name first.

```python
names = ["Gaurav Halnawar", "Priya Patil", "Rahul Sharma"]
for name in names:
    print(name.split()[0])
```

**Expected output:**

```text
Gaurav
Priya
Rahul
```

## Best practices

- Use meaningful names rather than str, which shadows the built-in type.
- Prefer f-strings, split(), join() and membership tests over unnecessary manual parsing.
- Avoid naming your script string.py; it can shadow Python's standard-library string module.

## Practice exercises

- [ ] Extract the environment from dev-api-server.
- [ ] Normalize a list of server names with whitespace and mixed case.
- [ ] Extract a username from an IAM ARN with an optional path.

## Run this lesson

From the course root:

```bash
python3 string/string_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#textseq)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
