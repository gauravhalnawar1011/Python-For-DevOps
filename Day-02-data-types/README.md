# Day 02 — Python Data Types for DevOps & MLOps

A practical foundation for writing Python automation, processing configuration and API responses, analyzing logs, and working with machine-learning data.

**Requirements:** Python 3.12 or 3.13 recommended. No external packages, cloud credentials or internet connection are required for the examples. Basic variables and print() are helpful.

## What is a data type?

Python objects carry a type that controls the operations they support. Python is dynamically typed: a name can be rebound to another object with a different type. It is strongly typed: many incompatible operations raise errors rather than silently converting values.

```python
server = "web01"
port = 8080
cpu = 75.5
print(type(server), type(port), type(cpu))
```

## Type reference

| Category | Types | Example | Mutable? |
| --- | --- | --- | --- |
| Text | str | `"web01"` | No |
| Numeric | int, float, complex | `8080`, `75.5`, `2+3j` | No |
| Sequence | list | `["web01", "db01"]` | Yes |
| Sequence | tuple | `("web01", 443)` | No |
| Sequence | range | `range(5)` | No |
| Mapping | dict | `{"host": "web01"}` | Yes |
| Set | set | `{80, 443}` | Yes |
| Set | frozenset | `frozenset({80, 443})` | No |
| Boolean | bool | `True` | No |
| Binary | bytes | `b"hello"` | No |
| Binary | bytearray | `bytearray(b"hello")` | Yes |
| Binary | memoryview | `memoryview(b"hello")` | Depends on underlying buffer |
| Absence | NoneType | `None` | No |
| Custom | user-defined classes | `Server("web01", 443)` | Depends on the class |

This curriculum covers the principal everyday built-in data types, not every specialized runtime object (such as functions, modules, iterators and exceptions). Regex is an additional text-processing topic, not a data type.

## Folder structure

```text
day-03-python-data-types/
├── README.md
├── string/
│   ├── string.md
│   └── string_examples.py
├── numeric/
│   ├── numeric.md
│   └── numeric_examples.py
├── list/
│   ├── list.md
│   └── list_examples.py
├── tuple/
│   ├── tuple.md
│   └── tuple_examples.py
├── range/
│   ├── range.md
│   └── range_examples.py
├── dictionary/
│   ├── dictionary.md
│   └── dictionary_examples.py
├── set/
│   ├── set.md
│   └── set_examples.py
├── boolean/
│   ├── boolean.md
│   └── boolean_examples.py
├── binary/
│   ├── binary.md
│   └── binary_examples.py
├── none/
│   ├── none.md
│   └── none_examples.py
├── custom_types/
│   ├── custom_types.md
│   └── custom_types_examples.py
└── regex/
    ├── regex.md
    └── regex_examples.py
```

## Lesson index

| Order | Lesson | Notes | Python examples |
| --- | --- | --- | --- |
| 01 | Strings (`str`) | [string.md](string/string.md) | [string_examples.py](string/string_examples.py) |
| 02 | Numeric types (`int`, `float`, `complex`) | [numeric.md](numeric/numeric.md) | [numeric_examples.py](numeric/numeric_examples.py) |
| 03 | Lists (`list`) | [list.md](list/list.md) | [list_examples.py](list/list_examples.py) |
| 04 | Tuples (`tuple`) | [tuple.md](tuple/tuple.md) | [tuple_examples.py](tuple/tuple_examples.py) |
| 05 | Ranges (`range`) | [range.md](range/range.md) | [range_examples.py](range/range_examples.py) |
| 06 | Dictionaries (`dict`) | [dictionary.md](dictionary/dictionary.md) | [dictionary_examples.py](dictionary/dictionary_examples.py) |
| 07 | Sets (`set`, `frozenset`) | [set.md](set/set.md) | [set_examples.py](set/set_examples.py) |
| 08 | Booleans (`bool`) | [boolean.md](boolean/boolean.md) | [boolean_examples.py](boolean/boolean_examples.py) |
| 09 | Binary types (`bytes`, `bytearray`, `memoryview`) | [binary.md](binary/binary.md) | [binary_examples.py](binary/binary_examples.py) |
| 10 | None (`NoneType`) | [none.md](none/none.md) | [none_examples.py](none/none_examples.py) |
| 11 | Custom types (classes and dataclasses) | [custom_types.md](custom_types/custom_types.md) | [custom_types_examples.py](custom_types/custom_types_examples.py) |
| 12 | Regular expressions (bonus) | [regex.md](regex/regex.md) | [regex_examples.py](regex/regex_examples.py) |

## Important fundamentals

### Built-in functions versus methods

```python
name = "DevOps"
print(len(name))     # Built-in function
print(name.upper()) # String method
print(type(name))   # Inspect type
print(isinstance(name, str))
```

Use help(str) or help(str.split) to learn available operations; use dir(str) to inspect attributes.

### Type conversion

| Expression | Result |
| --- | --- |
| `int("8080")` | `8080` |
| `float("75.5")` | `75.5` |
| `str(443)` | `"443"` |
| `list((1, 2))` | `[1, 2]` |
| `tuple([1, 2])` | `(1, 2)` |
| `set([1, 1, 2])` | a set containing 1 and 2 |
| `bool("")` | `False` |
| `"hello".encode("utf-8")` | `b"hello"` |

Invalid conversions may raise TypeError or ValueError. Validate input before applying it to infrastructure changes.

### Choosing a type

- Text, logs and names: str.
- Counts and port numbers: int.
- Approximate measurements: float.
- Ordered inventories: list.
- Fixed records: tuple.
- API JSON mappings: dict.
- Unique permission names or ports: set.
- Status flags: bool.
- Artifact content: bytes.
- Missing optional values: None.
- Structured domain objects: classes and dataclasses.

## Run examples

From the repository root:

```bash
python3 string/string_examples.py
python3 numeric/numeric_examples.py
python3 dictionary/dictionary_examples.py
```

On Windows, use your verified Python command (for example, python instead of python3). Each script contains numbered example functions and executes them when run directly. Individual code blocks in the lessons are independent and can be pasted into a Python interpreter.

## Best practices

- Follow PEP 8; use descriptive snake_case variable and function names and PascalCase classes.
- Avoid shadowing built-ins (str, list, dict, type, sum) and standard-library module names. In particular, use string_examples.py rather than string.py.
- Prefer clear standard functions and methods to reinventing basic operations.
- Check input types, missing values and boundaries rather than assuming that API responses are always valid.
- Choose appropriate data structures before writing a complex script.
- Understand mutability and copying before editing nested collections.
- Do not hardcode credentials in examples or commit .env files containing secrets.
- Use sample data for practice and avoid mutating real cloud resources while learning.

## Official documentation

- [Built-in types](https://docs.python.org/3.13/library/stdtypes.html)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [Data structures tutorial](https://docs.python.org/3.13/tutorial/datastructures.html)
- [Classes](https://docs.python.org/3.13/tutorial/classes.html)
- [Regular expressions](https://docs.python.org/3.13/library/re.html)
- [PEP 8](https://peps.python.org/pep-0008/)

## Validation

All executable lesson scripts and their individual examples were run locally on Python 3.12; the displayed outputs were generated from the individual examples. No live AWS operations are performed.
