# Day 03 — Python Keywords, Variables, Scope and Naming Conventions

> **Course:** Python for DevOps & MLOps  
> **Level:** Beginner | **Suggested duration:** 2–3 hours  
> **Prerequisites:** Python installation, basic syntax and data types  
> **Python version:** 3.12 or 3.13

## Learning objectives

- Understand the relationship between keywords, data types, operators and programming logic.
- Identify Python keywords and distinguish them from built-in functions.
- Create, access and update variables.
- Understand dynamic typing, identifiers and naming conventions.
- Understand local, enclosing, global and built-in scopes.
- Apply Python naming conventions and clean-code practices to DevOps scripts.

---

## 1. Four foundations of programming

When learning a programming language, it is useful to focus on four fundamental areas. This is a learning framework, not a formal definition of the structure of every programming language.

| Foundation | Purpose | Python example |
| --- | --- | --- |
| Keywords | Define language structure and control flow | `if`, `for`, `def` |
| Data types | Represent different kinds of values | `int`, `str`, `list` |
| Operators | Perform calculations and comparisons | `+`, `==`, `and` |
| Logical reasoning | Design a sequence of steps that solves a problem | Check whether a server needs attention |

### Example: Build a calculator

To build a calculator, we need:

1. Variables and data types to represent numbers.
2. Operators to perform arithmetic.
3. Keywords to select the appropriate operation.
4. Logic to determine what the program should do.

```python
first_number = 10
second_number = 5
operation = "add"

if operation == "add":
    print(first_number + second_number)
elif operation == "subtract":
    print(first_number - second_number)
else:
    print("Unsupported operation")
```

**Output:** `15`

Here, `if`, `elif` and `else` are keywords, `==` and `+` are operators, and the sequence of decisions is the program's logic.

---

## 2. What are keywords in Python?

Keywords are reserved words that have a predefined meaning in Python's syntax. They allow us to express decisions, loops, functions, exception handling and other language features.

Keywords are case-sensitive and cannot be used as ordinary variable, function or class names.

### Why do we need keywords?

Suppose we need to print every number from 1 to 100. Writing an individual `print()` statement for each number would create unnecessary repetition.

Instead, use a loop:

```python
for number in range(1, 101):
    print(number)
```

This prints every number from 1 through 100. The stop value of `range()` is excluded, so we use 101.

- `for` and `in` are keywords.
- `number` is a variable name.
- `range()` and `print()` are built-in callables, not keywords.
- The indented statement is the loop body.

A `while` loop can perform the same task:

```python
number = 1

while number <= 100:
    print(number)
    number += 1
```

Prefer a `for` loop when iterating over a known collection or range. Use `while` when repetition depends on a changing condition. Be careful to update the condition so a loop can terminate.

---

## 3. Complete list of Python keywords

Python 3.12 and 3.13 have 35 regular keywords.

| Category | Keyword | Purpose |
| --- | --- | --- |
| Boolean literals | `True` | Boolean true value |
| Boolean literals | `False` | Boolean false value |
| Special value | `None` | Represents the absence of a value |
| Logical operations | `and` | Evaluates the second operand only when the first is truthy |
| Logical operations | `or` | Evaluates the second operand only when the first is falsy |
| Logical operations | `not` | Negates a truth value |
| Conditional statements | `if` | Runs a block when its condition is truthy |
| Conditional statements | `elif` | Tests another condition |
| Conditional statements | `else` | Provides an alternative block; also used with loops and try |
| Loops | `for` | Iterates over an iterable |
| Loops | `while` | Repeats while a condition is truthy |
| Loops | `break` | Exits the innermost loop |
| Loops | `continue` | Skips to the next iteration |
| Membership and iteration | `in` | Tests membership or introduces an iterable in a loop |
| Identity | `is` | Tests whether two references point to the same object |
| Exception handling | `try` | Wraps code whose exceptions may need handling |
| Exception handling | `except` | Handles matching exceptions |
| Exception handling | `finally` | Runs cleanup as control leaves a try statement |
| Exception handling | `raise` | Raises an exception |
| Debugging | `assert` | Checks a condition for debugging; may be disabled |
| Functions | `def` | Defines a function |
| Functions | `return` | Exits a function, optionally supplying a result |
| Functions | `lambda` | Creates a function using a single expression |
| Generators | `yield` | Produces a value and suspends a generator |
| Object-oriented programming | `class` | Defines a class |
| Imports | `import` | Makes a module or its components available |
| Imports | `from` | Identifies the source of an import |
| Aliasing and binding | `as` | Binds an alias or a context-managed/exception value |
| Scope | `global` | Makes a name refer to the current module's global namespace |
| Scope | `nonlocal` | Makes a name refer to a binding in an enclosing function |
| Context management | `with` | Manages resource entry and cleanup |
| Placeholder | `pass` | Performs no operation |
| Deletion | `del` | Removes a name binding or an item/attribute |
| Asynchronous programming | `async` | Introduces an asynchronous function, iterator or context manager |
| Asynchronous programming | `await` | Suspends an asynchronous coroutine until an awaitable completes |

> Python uses `try` and `except`, not `try` and `catch`. Python's syntax for booleans is `True` and `False`, not lowercase `true` or `false`.

### Soft keywords

Some words are special only in particular syntax contexts. They can still be ordinary identifiers elsewhere, though descriptive alternatives are preferable.

| Soft keyword (Python 3.12/3.13) | Purpose |
| --- | --- |
| `match` | Starts structural pattern matching |
| `case` | Defines a pattern to match |
| `_` | Wildcard in a match pattern |
| `type` | Introduces a type alias in the type statement |

```python
status = "running"

match status:
    case "running":
        print("Server is running")
    case "stopped":
        print("Server is stopped")
    case _:
        print("Unknown status")
```

**Output:** `Server is running`

### View the keyword list on your Python installation

Python provides the standard-library `keyword` module.

```python
import keyword

print(len(keyword.kwlist))
print(keyword.kwlist)
print(keyword.softkwlist)
print(keyword.iskeyword("for"))
print(keyword.iskeyword("print"))
print(keyword.issoftkeyword("match"))
```

On Python 3.12 and 3.13, the count is 35. The last three results are `True`, `False` and `True`. The keyword list may change in later Python versions.

---

## 4. Important keyword examples for DevOps

### 4.1 Conditions: if, elif, else

```python
cpu_usage = 85

if cpu_usage >= 90:
    print("Critical")
elif cpu_usage >= 80:
    print("Warning")
else:
    print("Normal")
```

**Output:** `Warning`

The thresholds are illustrative teaching values, not universal production alerting thresholds.

### 4.2 Logical operations: and, or, not

```python
server_running = True
maintenance_mode = False

if server_running and not maintenance_mode:
    print("Application is available")
```

**Output:** `Application is available`

`and` and `or` short-circuit and may return an operand rather than a Boolean. For conditions involving actual Boolean values, their behavior is straightforward.

### 4.3 Membership, break and continue

```python
servers = ["web01", "db01", "api01"]

for server in servers:
    if server == "db01":
        continue
    print(server)

print("api01" in servers)
```

**Output:**

```text
web01
api01
True
```

```python
for port in [80, 443, 8080]:
    if port == 443:
        print("HTTPS port found")
        break
```

**Output:** `HTTPS port found`

### 4.4 Exception handling: try, except, finally

```python
raw_port = "invalid"

try:
    port = int(raw_port)
    print(port)
except ValueError:
    print("Invalid port number")
finally:
    print("Validation completed")
```

**Output:**

```text
Invalid port number
Validation completed
```

Catch specific exceptions. Do not use a broad exception handler to silently ignore failures.

### 4.5 Functions: def and return

```python
def calculate_usage(used_gib, total_gib):
    return used_gib / total_gib * 100


disk_usage = calculate_usage(75, 100)
print(f"Disk usage: {disk_usage:.1f}%")
```

**Output:** `Disk usage: 75.0%`

This example assumes a positive total capacity. Validate inputs in production.

### 4.6 Identity: is versus equality

```python
first = [80, 443]
second = [80, 443]
alias = first

print(first == second)
print(first is second)
print(first is alias)
```

**Output:**

```text
True
False
True
```

Use `==` to compare values. Use `is` to check object identity, especially when testing for `None`.

---

## 5. What is a variable in Python?

A variable is a name bound to a Python object. It allows us to refer to a value, reuse it and update the binding.

```python
server_name = "web01"
port = 8080
cpu_usage = 75.5
is_running = True

print(server_name)
print(port)
print(type(cpu_usage))
```

**Output:**

```text
web01
8080
<class 'float'>
```

The assignment operator `=` binds a name to the object on its right. Python does not require an explicit type declaration before assigning a value.

### 5.1 Assignment and reassignment

```python
port = 80
print(port)

port = 443
print(port)
```

**Output:**

```text
80
443
```

### 5.2 Dynamic typing and optional type hints

Python allows a name to refer to objects of different types during execution.

```python
value = 8080
print(type(value))

value = "8080"
print(type(value))
```

**Output:**

```text
<class 'int'>
<class 'str'>
```

Although reassignment is allowed, avoid unnecessarily changing the intended type of a configuration variable. It makes scripts harder to maintain.

Type annotations document expected types:

```python
server_name: str = "web01"
port: int = 443
https_enabled: bool = True
print(f"{server_name}:{port}")
```

**Output:** `web01:443`

Annotations support static analysis but do not enforce types at runtime by themselves.

### 5.3 Multiple assignment and unpacking

```python
server_name, port = "web01", 443
primary, secondary = "web01", "web02"
primary, secondary = secondary, primary

print(server_name, port)
print(primary, secondary)
```

**Output:**

```text
web01 443
web02 web01
```

### 5.4 Constants

Python does not enforce ordinary constants. By convention, module-level constants use uppercase names separated by underscores.

```python
DEFAULT_PORT = 443
MAX_RETRIES = 3
REQUEST_TIMEOUT_SECONDS = 10

print(DEFAULT_PORT, MAX_RETRIES, REQUEST_TIMEOUT_SECONDS)
```

**Output:** `443 3 10`

Treat constants as values that should not be reassigned.

### 5.5 Names and mutable objects

Assigning one variable to another does not automatically copy its object.

```python
servers = ["web01"]
backup = servers
backup.append("web02")

print(servers)

independent = servers.copy()
independent.append("db01")
print(servers)
print(independent)
```

**Output:**

```text
['web01', 'web02']
['web01', 'web02']
['web01', 'web02', 'db01']
```

A list copy is shallow: nested mutable objects may still be shared.

---

## 6. Identifier rules and naming conventions

Identifiers are names used for variables, functions, classes and other program elements.

### Rules

- An identifier may begin with a letter or underscore, but not a digit.
- It may contain letters, digits and underscores; Python also allows certain Unicode characters.
- Names are case-sensitive: `port` and `Port` are different names.
- Ordinary Python keywords cannot be identifiers.
- Spaces and hyphens cannot form part of an identifier.

### Valid and invalid examples

| Valid name | Invalid name | Reason |
| --- | --- | --- |
| `server_name` | `server name` | Spaces are not allowed |
| `port_1` | `1port` | Cannot begin with a digit |
| `max_retries` | `max-retries` | Hyphen is interpreted as subtraction |
| `class_name` | `class` | Reserved keyword |
| `is_active` | `is-active` | Hyphen is not allowed |

To check a proposed identifier:

```python
import keyword

name = "server_name"
print(name.isidentifier() and not keyword.iskeyword(name))
name = "class"
print(name.isidentifier() and not keyword.iskeyword(name))
```

**Output:**

```text
True
False
```

### PEP 8 naming conventions

| Convention | Example | Recommended usage |
| --- | --- | --- |
| snake_case | `server_name` | Variables and functions |
| PascalCase (CapWords) | `ServerManager` | Classes |
| UPPER_SNAKE_CASE | `MAX_RETRIES` | Constants |
| camelCase | `serverName` | Valid, but avoid for new Python variables unless required by an existing interface |
| kebab-case | `server-name` | File names, URLs or external resource names, not Python identifiers |
| Leading underscore | `_internal_helper` | Non-public implementation detail by convention |

Use lowercase file/module names, for example `server_health.py`. Python package names should be short and lowercase; avoid underscores in package names where practical.

### Good and poor naming

```python
# Clear names
server_name = "web01"
student_count = 10
timeout_seconds = 30
is_healthy = True

# Valid but unclear
s = "web01"
n = 10

print(server_name, student_count, timeout_seconds, is_healthy)
```

The following declarations are **invalid Python syntax** and must not be copied into an executable script:

```text
class = "Python"
server-name = "web01"
1port = 8080
```

Avoid shadowing built-in names such as `list`, `str`, `dict`, `type`, `sum` and `id`. For example, use `server_list` instead of `list`, and `resource_id` instead of `id`.

---

## 7. Variable scope: LEGB rule

Scope determines where a name can be resolved. For ordinary names inside functions, Python searches the following namespaces in order:

```text
Local -> Enclosing -> Global -> Built-in
  L          E          G          B
```

| Scope | Meaning |
| --- | --- |
| Local | Names defined in the current function |
| Enclosing | Names in surrounding functions |
| Global | Names defined at module level |
| Built-in | Names supplied by Python, such as print and len |

### 7.1 Local variables

```python
def check_server():
    status = "running"
    print(status)


check_server()
```

**Output:** `running`

Accessing `status` outside the function raises `NameError`, unless another binding with that name exists in an accessible scope.

### 7.2 Global variables

```python
REGION = "ap-south-1"


def show_region():
    print(REGION)


show_region()
print(REGION)
```

**Output:**

```text
ap-south-1
ap-south-1
```

Reading a module-level variable inside a function does not require the `global` keyword.

### 7.3 Local versus global names (shadowing)

```python
environment = "production"


def deploy():
    environment = "development"
    print("Inside:", environment)


deploy()
print("Outside:", environment)
```

**Output:**

```text
Inside: development
Outside: production
```

Assigning a local variable does not change the module-level binding.

### 7.4 The global keyword

The `global` statement allows a function to rebind a module-level name.

```python
retry_count = 0


def increment_retry():
    global retry_count
    retry_count += 1


increment_retry()
print(retry_count)
```

**Output:** `1`

This demonstrates the keyword, but mutable global state can introduce hidden dependencies and make tests difficult. Prefer passing values into functions and returning results.

```python
def increment_retry(retry_count):
    return retry_count + 1


retry_count = 0
retry_count = increment_retry(retry_count)
print(retry_count)
```

**Output:** `1`

### 7.5 Enclosing scope and nonlocal

```python
def outer():
    attempts = 0

    def inner():
        nonlocal attempts
        attempts += 1

    inner()
    print(attempts)


outer()
```

**Output:** `1`

Use `nonlocal` to rebind an existing name from an enclosing function. It is not the same as `global`.

### 7.6 Built-in scope

```python
servers = ["web01", "db01"]
print(len(servers))
```

**Output:** `2`

Python resolves `len` and `print` from its built-in namespace.

### 7.7 Do if and for blocks create their own scope?

Ordinary `if`, `for` and `while` blocks do not create a new function-level scope.

```python
if True:
    status = "ready"

for number in range(3):
    pass

print(status)
print(number)
```

**Output:**

```text
ready
2
```

Comprehensions and classes have additional scoping rules that are covered in later lessons.

### 7.8 Variable scope versus object lifetime

Scope and lifetime are different concepts:

- **Scope:** Where a name can be accessed.
- **Lifetime:** How long an object remains alive.

Function-local bindings are normally confined to a particular function call. However, a local object can survive the call if it is returned or referenced elsewhere. Module-level bindings ordinarily persist while their module remains loaded, unless changed or deleted.

```python
def get_servers():
    inventory = ["web01", "db01"]
    return inventory


servers = get_servers()
print(servers)
```

**Output:** `['web01', 'db01']`

The local name `inventory` cannot be used directly outside the function, but the returned list remains accessible through `servers`.

---

## 8. DevOps practical: Web server configuration

### Scenario

A DevOps engineer needs to manage a simple web server configuration and switch from HTTP to HTTPS. Use variables, constants, type hints and a reusable function.

Create a file named `server_config.py`.

```python
DEFAULT_HTTP_PORT = 80
DEFAULT_HTTPS_PORT = 443
MAX_CONNECTIONS = 1000


def show_configuration(server_name: str, https_enabled: bool) -> None:
    port = DEFAULT_HTTPS_PORT if https_enabled else DEFAULT_HTTP_PORT
    protocol = "https" if https_enabled else "http"

    print(f"Server: {server_name}")
    print(f"Endpoint: {protocol}://{server_name}:{port}")
    print(f"HTTPS enabled: {https_enabled}")
    print(f"Maximum connections: {MAX_CONNECTIONS}")


if __name__ == "__main__":
    server_name = "web01.example.com"
    https_enabled = False

    print("Initial configuration:")
    show_configuration(server_name, https_enabled)

    https_enabled = True
    print("\nUpdated configuration:")
    show_configuration(server_name, https_enabled)
```

Run:

```bash
python3 server_config.py
```

Expected output:

```text
Initial configuration:
Server: web01.example.com
Endpoint: http://web01.example.com:80
HTTPS enabled: False
Maximum connections: 1000

Updated configuration:
Server: web01.example.com
Endpoint: https://web01.example.com:443
HTTPS enabled: True
Maximum connections: 1000
```

This is a configuration simulation; it does not configure a real web server, open a port, install a certificate or enable TLS. In production, use appropriate infrastructure/configuration tooling, validate settings and manage secrets securely.

The HTTPS flag is used to derive the protocol and port, avoiding contradictory default settings in this example. HTTPS is not enabled merely by using port 443.

---

## 9. Industry best practices checklist

- Use descriptive snake_case variable and function names.
- Use PascalCase for classes and UPPER_SNAKE_CASE for module-level constants.
- Use four spaces per indentation level; do not mix tabs and spaces.
- Use meaningful units in names, such as `timeout_seconds` and `disk_used_gib`.
- Prefer `is_enabled`, `has_access` and similar names for Boolean flags.
- Use built-in functions and standard-library tools where appropriate.
- Keep variables close to where they are used.
- Prefer local variables, function parameters and return values over mutable global state.
- Use type hints where they improve clarity.
- Avoid using assertions for required input validation; raise suitable exceptions instead.
- Avoid hardcoding cloud credentials, API tokens and passwords. Use approved secret stores or secure configuration mechanisms.
- Keep configuration separate from business logic; avoid duplicating values that can be derived.
- Never assume that a value is valid just because it has a type annotation.
- Use a linter and formatter such as Ruff in larger projects; follow the team's established style.

## 10. Hands-on exercises

1. Print all numbers from 1 to 100 using both a for loop and a while loop.
2. Find how many regular and soft keywords are available in your installed Python version.
3. Create variables for an EC2 instance ID, region, instance type and running status.
4. Calculate whether CPU usage is normal, warning or critical using if/elif/else.
5. Print all server names except one specific name using continue.
6. Create a function with a local variable and observe what happens when you try to access it outside the function.
7. Demonstrate global and local variables with the same name.
8. Rewrite a function that modifies a global variable so it uses parameters and a return value instead.
9. Convert poor variable names to PEP 8 naming conventions.
10. Extend the web server configuration example to accept a port and validate that it is an integer between 1 and 65535. Remember that bool is a subclass of int; reject Boolean values if strict integer input is required.

## 11. Interview questions

1. What is a keyword in Python? Can it be used as a variable name?
2. What is the difference between a keyword and a built-in function?
3. What is the difference between a regular keyword and a soft keyword?
4. Why is Python dynamically typed?
5. What is the difference between assignment and equality comparison?
6. What is the difference between a local and a global variable?
7. Explain the LEGB rule.
8. What is the difference between global and nonlocal?
9. What is the difference between scope and object lifetime?
10. What is the difference between is and ==?
11. What naming conventions does PEP 8 recommend?
12. Does Python enforce constants or type annotations at runtime?
13. Why should production automation avoid unnecessary global state?
14. Why should scripts use specific exception handlers rather than ignoring all exceptions?

## Official references

- [Python lexical analysis: identifiers and keywords](https://docs.python.org/3.13/reference/lexical_analysis.html#identifiers)
- [Python keyword module](https://docs.python.org/3.13/library/keyword.html)
- [Python execution model: naming and binding](https://docs.python.org/3.13/reference/executionmodel.html#naming-and-binding)
- [Python scopes and namespaces](https://docs.python.org/3.13/tutorial/classes.html#python-scopes-and-namespaces)
- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Python Boolean operations](https://docs.python.org/3.13/reference/expressions.html#boolean-operations)
- [PEP 8 — Naming conventions and style](https://peps.python.org/pep-0008/#naming-conventions)

---

**Key takeaway:** Keywords describe program structure, variables name objects, and logical reasoning connects these building blocks into maintainable automation. Choose clear names and keep state explicit rather than relying on hidden global dependencies.
