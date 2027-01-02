# Day 07 — Conditional Statements in Python

> Python for DevOps & MLOps | Beginner to intermediate | Python 3.12 or 3.13

Conditional statements allow a program to take different actions based on values, comparisons and structured inputs. For example, a monitoring script can decide whether a disk usage threshold has been crossed, or a CLI can accept or reject an instance type based on policy.

## Learning objectives

- Explain why programming requires decisions.
- Write if, if/else and if/elif/else blocks.
- Combine conditions and avoid unnecessary nesting.
- Use conditional expressions for simple value selection.
- Understand match-case, guards, capture patterns and wildcard fallback.
- Explain when to choose each technique in interviews.

## Lesson index

| Lesson | Notes | Executable examples | Examples |
| --- | --- | --- | ---: |
| 01 | [If Statement.md](01-Notes/If%20Statement.md) | [01_if_statement.py](02-Examples/01_if_statement.py) | 6 |
| 02 | [If Else Statement.md](01-Notes/If%20Else%20Statement.md) | [02_if_else_statement.py](02-Examples/02_if_else_statement.py) | 6 |
| 03 | [If Elif Else Statement.md](01-Notes/If%20Elif%20Else%20Statement.md) | [03_if_elif_else.py](02-Examples/03_if_elif_else.py) | 6 |
| 04 | [Nested and Logical Conditions.md](01-Notes/Nested%20and%20Logical%20Conditions.md) | [04_nested_conditions.py](02-Examples/04_nested_conditions.py) | 6 |
| 05 | [Conditional Expressions.md](01-Notes/Conditional%20Expressions.md) | [05_conditional_expressions.py](02-Examples/05_conditional_expressions.py) | 6 |
| 06 | [Match Case Statement.md](01-Notes/Match%20Case%20Statement.md) | [06_match_case_statement.py](02-Examples/06_match_case_statement.py) | 9 |


## Syntax overview

```python
cpu = 85
if cpu >= 90:
    print("CRITICAL")
elif cpu >= 80:
    print("WARNING")
else:
    print("NORMAL")
```

The first truthy clause executes. The example thresholds are illustrative.

## Folder structure

```text
Day-07/
├── README.md
├── 01-Notes/
│   ├── If Statement.md
│   ├── If Else Statement.md
│   ├── If Elif Else Statement.md
│   ├── Nested and Logical Conditions.md
│   ├── Conditional Expressions.md
│   └── Match Case Statement.md
├── 02-Examples/
│   ├── 01_if_statement.py
│   ├── 02_if_else_statement.py
│   ├── 03_if_elif_else.py
│   ├── 04_nested_conditions.py
│   ├── 05_conditional_expressions.py
│   ├── 06_match_case_statement.py
│   └── 07_sunday_input.py
├── 03-Assignments/
│   ├── README.md
│   └── solutions.py
├── 04-Projects/
│   ├── README.md
│   ├── ec2_instance_check.py
│   ├── event_router.py
│   └── test_projects.py
└── 05-Interview/
    └── README.md
```

## Getting started

From the extracted Day-07 folder:

```bash
python3 --version
python3 02-Examples/01_if_statement.py
python3 02-Examples/06_match_case_statement.py
python3 02-Examples/07_sunday_input.py
python3 04-Projects/ec2_instance_check.py t2.micro
python3 04-Projects/event_router.py
python3 -m unittest discover -s 04-Projects -p "test_*.py" -v
```

The Sunday program prints a prompt and only prints the day on a Sunday match. Use the verified Python command on Windows. Python 3.10+ is necessary for match. No external dependencies or cloud credentials are required.

## Assignments and interview preparation

- [Student assignments](03-Assignments/README.md)
- [Reference solutions](03-Assignments/solutions.py)
- [DevOps practical projects](04-Projects/README.md)
- [25 interview-ready Q&As](05-Interview/README.md)

## Important standards

- Use == for equality, not =.
- Use four spaces per indentation level. Do not mix tabs and spaces.
- Use explicit validation and safe fallbacks.
- Choose if for ranges/Boolean logic, and match for literal/structural dispatch when clearer.
- The example EC2 allowlist is training policy only, not billing or deployment authorization.
- No live infrastructure change is performed.

## Suggested delivery

- if, if/else, elif: 45 minutes.
- Nested and logical conditions, conditional expressions: 35 minutes.
- match-case: 45 minutes.
- Assignments, projects, interview practice: 45 minutes.

## Official references

- [Python control flow](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Structural pattern matching](https://docs.python.org/3.13/reference/compound_stmts.html#the-match-statement)
- [PEP 636](https://peps.python.org/pep-0636/)
- [PEP 8](https://peps.python.org/pep-0008/)
- [AWS EC2 Free Tier usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html)

## Validation

All individual lesson snippets and combined scripts were executed on Python 3.12 and their displayed outputs compared. The interactive Sunday example was tested on Sunday and Monday. Six unit tests passed, including CLI usage, role-independent policy checks and structured event routing.
