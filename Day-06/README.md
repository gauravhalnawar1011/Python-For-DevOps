# Day 06 — Python Operators

> Python for DevOps & MLOps | Beginner to intermediate | Python 3.12 or 3.13

Operators are symbols or keywords used to compute values, compare objects and combine conditions. An operand is a value or expression supplied to an operator. This module separates each operator family into its own lesson and executable example file. Assignment is a statement in Python; operator precedence is an expression grouping concept, not an operator family. The organization follows common beginner-course terminology.

## Learning objectives

- Perform arithmetic and assignment operations.
- Compare values and combine conditions.
- Understand membership, identity, bit masks and expression precedence.
- Apply operators to DevOps resource utilization, configuration, logging and deployment readiness.

## Lesson index

| Order | Notes | Runnable examples | Examples |
| --- | --- | --- | ---: |
| 01 | [Arithmetic Operators.md](01-Notes/Arithmetic%20Operators.md) | [01_arithmetic_operators.py](02-Examples/01_arithmetic_operators.py) | 9 |
| 02 | [Assignment Operators.md](01-Notes/Assignment%20Operators.md) | [02_assignment_operators.py](02-Examples/02_assignment_operators.py) | 8 |
| 03 | [Relational Operators.md](01-Notes/Relational%20Operators.md) | [03_relational_operators.py](02-Examples/03_relational_operators.py) | 7 |
| 04 | [Logical Operators.md](01-Notes/Logical%20Operators.md) | [04_logical_operators.py](02-Examples/04_logical_operators.py) | 7 |
| 05 | [Identity Operators.md](01-Notes/Identity%20Operators.md) | [05_identity_operators.py](02-Examples/05_identity_operators.py) | 6 |
| 06 | [Membership Operators.md](01-Notes/Membership%20Operators.md) | [06_membership_operators.py](02-Examples/06_membership_operators.py) | 7 |
| 07 | [Bitwise Operators.md](01-Notes/Bitwise%20Operators.md) | [07_bitwise_operators.py](02-Examples/07_bitwise_operators.py) | 7 |
| 08 | [Operator Precedence.md](01-Notes/Operator%20Precedence.md) | [08_operator_precedence.py](02-Examples/08_operator_precedence.py) | 8 |

## Folder structure

```text
Day-06/
├── README.md
├── 01-Notes/
│   ├── Arithmetic Operators.md
│   ├── Assignment Operators.md
│   ├── Relational Operators.md
│   ├── Logical Operators.md
│   ├── Identity Operators.md
│   ├── Membership Operators.md
│   ├── Bitwise Operators.md
│   └── Operator Precedence.md
├── 02-Examples/
│   ├── 01_arithmetic_operators.py
│   ├── 02_assignment_operators.py
│   ├── 03_relational_operators.py
│   ├── 04_logical_operators.py
│   ├── 05_identity_operators.py
│   ├── 06_membership_operators.py
│   ├── 07_bitwise_operators.py
│   └── 08_operator_precedence.py
├── 03-Assignments/
│   ├── README.md
│   └── solutions.py
└── 04-Projects/
    ├── README.md
    ├── deployment_readiness.py
    └── test_deployment_readiness.py
```

## Getting started

Extract the ZIP and navigate to Day-06:

```bash
python3 --version
python3 02-Examples/01_arithmetic_operators.py
python3 02-Examples/02_assignment_operators.py
python3 04-Projects/deployment_readiness.py
python3 -m unittest discover -s 04-Projects -p "test_*.py" -v
```

On Windows, use your verified Python command (for example python). No pip dependencies are needed.

## Practice

- [Student assignment](03-Assignments/README.md)
- [Instructor solutions](03-Assignments/solutions.py)
- [Deployment readiness simulator](04-Projects/README.md)

## Suggested teaching sequence

1. Arithmetic and assignment — 60 minutes.
2. Relational, logical, identity and membership — 90 minutes.
3. Bitwise and precedence — 60 minutes (bitwise can be optional for freshers).
4. Assignment and project — 60 minutes.

## Developer standards

- Use clear names, four-space indentation and readable expressions.
- Test boundary cases, missing values and invalid input.
- Use standard-library helpers for specialized tasks.
- Do not use training examples to modify production resources.

## Official documentation

- [Python expressions and operator precedence](https://docs.python.org/3.13/reference/expressions.html)
- [Python assignment statements](https://docs.python.org/3.13/reference/simple_stmts.html)
- [Built-in types](https://docs.python.org/3.13/library/stdtypes.html)
- [PEP 8](https://peps.python.org/pep-0008/)

## Validation

All snippets and combined lesson scripts were executed locally with Python 3.12; expected outputs were generated from individual examples and compared to the combined scripts. Assignment solutions and the simulator were executed, and six unittest tests passed. All examples work offline.
