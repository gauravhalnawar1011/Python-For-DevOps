# Day 06 — Python Operators Assignment

## Instructions

Use Python 3.12 or 3.13. Create independent scripts or functions. Use descriptive names, four-space indentation and meaningful output. Predict the results before running. No AWS account or third-party dependencies are required.

## Task 1 — Arithmetic

Set a = 10 and b = 5. Print addition, subtraction, multiplication, true division, floor division, remainder and 2 ** 3. Expected: 15, 5, 50, 2.0, 2, 0, 8. Handle division by zero.

## Task 2 — Comparison

Compare a and b with <, >, <=, >=, ==, !=. Expected: False, True, False, True, False, True.

## Task 3 — Logical

Set x = True and y = False. Print x and y, x or y, not x, and not y as four separate expressions. Expected: False, True, False, True.

## Task 4 — Assignment

Set total = 10. Apply += 5, -= 3, *= 2 and /= 4 in that order. Expected final total: 6.0.

## Task 5 — Bitwise (optional for beginners)

Calculate 5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1 and 5 >> 1. Expected: 1, 7, 6, -6, 10, 2. Display nonnegative results in binary.

## Task 6 — Identity and membership

Create a list containing 1 to 5, its alias and an equal independent list. Test whether the alias and copy are the original object, whether the copy has equal values, whether 3 is present, and whether 6 is absent. Expected: True, False, True, True, True.

## Task 7 — Precedence

Predict 5 + 3 * 2, (5 + 3) * 2, 2 ** 3 ** 2, -2 ** 2 and (-2) ** 2. Expected: 11, 16, 512, -4, 4.

## Task 8 — DevOps: disk utilization

Given total_gib = 100 and used_gib = 85, calculate utilization. Classify using illustrative thresholds: critical >= 90%, warning >= 80%, normal otherwise. Reject nonpositive capacity and usage outside 0 to total. Expected: 85.0%, WARNING.

## Task 9 — DevOps: deployment check

Require tests and scan to pass, no maintenance, and a target environment in dev, staging, production. Test a successful case, failed test, maintenance and invalid environment. Expected decisions: True, False, False, False. This is only a simulation, not deployment authorization.

## Interview questions

1. Explain / versus //.
2. Why is -10 // 3 equal to -4?
3. Distinguish =, == and :=.
4. Why does += on a list sometimes affect another variable?
5. Explain short-circuit evaluation.
6. Why is bool("False") True?
7. Distinguish is and ==.
8. Does in test dictionary keys or values?
9. Distinguish ** and ^.
10. Why is ~5 equal to -6?
11. Why is 2 ** 3 ** 2 equal to 512?
12. Why use parentheses and named conditions in deployment gates?

## Instructor resources

Attempt the tasks first. [Reference solutions](solutions.py) · [Capstone project](../04-Projects/README.md)
