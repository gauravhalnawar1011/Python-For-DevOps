# Dictionaries (`dict`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A dictionary maps unique hashable keys to values. It is mutable and preserves insertion order in modern Python. Values can be any type.

**Types / module:** `dict`

[Back to course index](../README.md) · [Run the examples](dictionary_examples.py)

## 1. Creation and access

[] raises KeyError for absent keys; get() can supply a default.

```python
server = {"name": "web01", "port": 8080, "status": "running"}
print(server["name"])
print(server.get("region", "unknown"))
```

**Expected output:**

```text
web01
unknown
```

## 2. Insert and update

Assigning an existing key replaces its value.

```python
server = {"name": "web01", "port": 80}
server["region"] = "ap-south-1"
server.update({"port": 443})
print(server)
```

**Expected output:**

```text
{'name': 'web01', 'port': 443, 'region': 'ap-south-1'}
```

## 3. Remove items

Use pop with a default when the key may be missing.

```python
server = {"name": "web01", "port": 80, "status": "running"}
print(server.pop("status", None))
del server["port"]
print(server)
```

**Expected output:**

```text
running
{'name': 'web01'}
```

## 4. Views and iteration

Dictionary views reflect subsequent mutations.

```python
server = {"name": "web01", "port": 443}
print(list(server.keys()))
print(list(server.values()))
for key, value in server.items():
    print(key, value)
```

**Expected output:**

```text
['name', 'port']
['web01', 443]
name web01
port 443
```

## 5. Nested configuration

Validate nested structure when reading external configuration.

```python
config = {"database": {"host": "db01", "port": 5432}}
print(config["database"]["host"])
```

**Expected output:**

```text
db01
```

## 6. Comprehension and counting

collections.Counter is another useful tool for counts.

```python
statuses = ["running", "stopped", "running"]
counts = {}
for status in statuses:
    counts[status] = counts.get(status, 0) + 1
print(counts)
print({name: len(name) for name in ["web", "database"]})
```

**Expected output:**

```text
{'running': 2, 'stopped': 1}
{'web': 3, 'database': 8}
```

## 7. Merge and shallow copy

The right-side value wins for duplicate keys.

```python
defaults = {"port": 80, "tls": False}
overrides = {"port": 443, "tls": True}
print(defaults | overrides)
print(defaults.copy())
```

**Expected output:**

```text
{'port': 443, 'tls': True}
{'port': 80, 'tls': False}
```

## 8. DevOps: API JSON parsing

JSON objects decode into dictionaries; not all JSON documents are objects.

```python
import json
response = '{"instance_id": "i-example", "state": "running"}'
instance = json.loads(response)
print(instance["instance_id"], instance["state"])
```

**Expected output:**

```text
i-example running
```

## Best practices

- Use descriptive keys and validate data from APIs.
- Never hardcode secrets in configuration examples.
- Use get only when a missing value is expected; do not silently hide required fields.

## Practice exercises

- [ ] Build an inventory keyed by server name.
- [ ] Count server states from a list.
- [ ] Merge environment-specific configuration with defaults.

## Run this lesson

From the course root:

```bash
python3 dictionary/dictionary_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#mapping-types-dict)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python data structures tutorial](https://docs.python.org/3.13/tutorial/datastructures.html)
