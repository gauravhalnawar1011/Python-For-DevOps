# Match Case Statement in Python

> Day 07 — Python for DevOps & MLOps | Python 3.12 / 3.13

[Course index](../README.md) · [Runnable examples](../02-Examples/06_match_case_statement.py)

## What and why?

Structural pattern matching was introduced in Python 3.10. match evaluates a subject and tries case patterns in order. The first matching pattern whose optional guard is truthy executes. It is not an ordinary switch with fallthrough. A wildcard case _ can provide a fallback.

## Syntax and practical examples

### 1. Literal alternatives

Use quoted literals for exact string alternatives.

```python
status = "running"
match status:
    case "running":
        print("Instance running")
    case "stopped":
        print("Instance stopped")
    case _:
        print("Other state")
```

**Expected output:**

```text
Instance running
```

### 2. OR patterns

The | symbol separates alternatives in a pattern, not a Boolean or bitwise expression.

```python
status_code = 503
match status_code:
    case 200 | 201:
        print("Success")
    case 401 | 403:
        print("Access issue")
    case 500 | 502 | 503:
        print("Server issue")
    case _:
        print("Other status")
```

**Expected output:**

```text
Server issue
```

### 3. CLI action routing

This prints plans; no service is started or stopped.

```python
action = "stop"
match action:
    case "start":
        print("Plan start")
    case "stop":
        print("Plan stop")
    case "restart":
        print("Plan restart")
    case _:
        print("Unknown action")
```

**Expected output:**

```text
Plan stop
```

### 4. Guard condition

Guards use normal Boolean conditions. A numeric range is usually clearer with if/elif/else.

```python
cpu = 85
match cpu:
    case value if value >= 90:
        print("CRITICAL")
    case value if value >= 80:
        print("WARNING")
    case _:
        print("NORMAL")
```

**Expected output:**

```text
WARNING
```

### 5. Sequence pattern and capture

Capture patterns bind part of the subject. A list/tuple-like sequence can match this pattern; strings are excluded from sequence patterns.

```python
command = ["deploy", "api"]
match command:
    case ["deploy", service]:
        print(f"Plan deployment for {service}")
    case ["status", service]:
        print(f"Check {service}")
    case _:
        print("Unsupported command")
```

**Expected output:**

```text
Plan deployment for api
```

### 6. Mapping pattern: structured API data

Mapping patterns require the specified keys; extra keys are allowed. The str() pattern checks the value type.

```python
event = {"action": "deploy", "service": "api", "region": "ap-south-1"}
match event:
    case {"action": "deploy", "service": str() as service}:
        print(f"Plan deploy: {service}")
    case {"action": "stop", "service": str() as service}:
        print(f"Plan stop: {service}")
    case _:
        print("Unsupported event")
```

**Expected output:**

```text
Plan deploy: api
```

### 7. No matching case

Without a matching case or wildcard, the match statement finishes without executing a case body.

```python
operation = "delete"
match operation:
    case "start":
        print("Start")
    case "stop":
        print("Stop")
print("Finished")
```

**Expected output:**

```text
Finished
```

### 8. No fallthrough

No break is needed; later cases do not execute after a selected case.

```python
state = "running"
match state:
    case "running":
        print("First matching case")
    case _:
        print("Fallback")
print("Done")
```

**Expected output:**

```text
First matching case
Done
```

### 9. If versus match

Both solve simple literal dispatch. Choose the clearer style.

```python
action = "restart"
if action == "start":
    print("Start")
elif action == "restart":
    print("Restart")
else:
    print("Unknown")

match action:
    case "start":
        print("Start")
    case "restart":
        print("Restart")
    case _:
        print("Unknown")
```

**Expected output:**

```text
Restart
Restart
```

## Best practices and common mistakes

- Python 3.10+ required; match and case are soft keywords.
- A bare name such as case running: captures a value instead of matching the string 'running'; use a quoted literal or a qualified constant such as State.RUNNING.
- Put an unguarded catch-all case last. A guard may fail and let later cases be tried.
- Match-case is not guaranteed faster than if/elif. Select it based on clarity and the shapes of your inputs.
- Use if/elif for numeric ranges, multiple independent Boolean conditions and straightforward validation.

## Practice exercises

- [ ] Route start/stop/restart commands.
- [ ] Handle HTTP status codes 200, 403, 404 and 503.
- [ ] Match a dictionary event containing an action and a service name.
- [ ] Write the same status dispatch using both if and match.

## Run

```bash
python3 02-Examples/06_match_case_statement.py
```

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Compound statements](https://docs.python.org/3.13/reference/compound_stmts.html)
- [Conditional expressions](https://docs.python.org/3.13/reference/expressions.html#conditional-expressions)
- [PEP 8](https://peps.python.org/pep-0008/)
- [PEP 636: structural pattern matching tutorial](https://peps.python.org/pep-0636/)
- [Match statement specification](https://docs.python.org/3.13/reference/compound_stmts.html#the-match-statement)
