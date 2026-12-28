# Custom types (classes and dataclasses)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

A class defines a user-created type. Objects are instances of classes. This is a short introduction; detailed OOP belongs in a later lesson.

**Types / module:** `class`

[Back to course index](../README.md) · [Run the examples](custom_types_examples.py)

## 1. Class and instance

Class names conventionally use PascalCase.

```python
class Server:
    def __init__(self, name, port):
        self.name = name
        self.port = port

server = Server("web01", 443)
print(server.name, server.port)
print(isinstance(server, Server))
```

**Expected output:**

```text
web01 443
True
```

## 2. Instance method

Use self to access instance attributes.

```python
class Server:
    def __init__(self, name, port):
        self.name = name
        self.port = port

    def endpoint(self):
        return f"{self.name}:{self.port}"

print(Server("api01", 8080).endpoint())
```

**Expected output:**

```text
api01:8080
```

## 3. Dataclass

dataclass generates common methods; annotations do not automatically validate input.

```python
from dataclasses import dataclass

@dataclass
class Resource:
    name: str
    region: str

resource = Resource("web01", "ap-south-1")
print(resource.name, resource.region)
```

**Expected output:**

```text
web01 ap-south-1
```

## 4. MLOps: represent experiment results

frozen prevents normal attribute reassignment; it is not deep immutability.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Experiment:
    model: str
    accuracy: float

result = Experiment("baseline", 0.87)
print(result.model, result.accuracy)
```

**Expected output:**

```text
baseline 0.87
```

## Best practices

- Choose descriptive class and attribute names.
- Prefer simple dictionaries for small one-off scripts; use classes where they improve structure.
- Use dataclasses for structured records and validate inputs separately.

## Practice exercises

- [ ] Create an EC2Instance class with ID and state.
- [ ] Create a dataclass for a model version.
- [ ] Add an endpoint method to a server class.

## Run this lesson

From the course root:

```bash
python3 custom_types/custom_types_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/tutorial/classes.html)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
