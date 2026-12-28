# None (`NoneType`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

None is a singleton used to express an absent or unspecified value. It is not zero, False, an empty string or the string 'None'.

**Types / module:** `NoneType`

[Back to course index](../README.md) · [Run the examples](none_examples.py)

## 1. Create and inspect

Use is None to test identity.

```python
public_ip = None
print(public_ip, type(public_ip))
print(public_ip is None)
```

**Expected output:**

```text
None <class 'NoneType'>
True
```

## 2. Distinguish empty values

Several distinct values are falsy; identity distinguishes None.

```python
print(None == 0, None == False, None == "")
print(bool(None), bool(""))
```

**Expected output:**

```text
False False False
False False
```

## 3. Missing dictionary keys

get alone cannot distinguish an explicitly stored None from a missing key without a sentinel or membership check.

```python
server = {"public_ip": None}
print(server.get("public_ip"))
print(server.get("region"))
print("public_ip" in server, "region" in server)
```

**Expected output:**

```text
None
None
True False
```

## 4. Functions without return values

A function without an explicit return value returns None.

```python
def report():
    print("Report complete")

result = report()
print(result is None)
```

**Expected output:**

```text
Report complete
True
```

## 5. DevOps: select an endpoint

Choose defaults explicitly when zero or empty string is meaningful.

```python
public_ip = None
private_ip = "10.0.1.20"
endpoint = private_ip if public_ip is None else public_ip
print(endpoint)
```

**Expected output:**

```text
10.0.1.20
```

## Best practices

- Use is None and is not None.
- Do not replace every falsy value with a default if zero or empty is valid.
- Document optional fields.

## Practice exercises

- [ ] Distinguish a missing port from a port set to zero.
- [ ] Check an optional API response field.
- [ ] Write a function that returns None when no resource matches.

## Run this lesson

From the course root:

```bash
python3 none/none_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#the-null-object)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
