# Conditional Statements — Interview Questions and Answers

## Most important comparison: if-elif-else vs match-case

| Situation | Best starting choice |
| --- | --- |
| Numeric threshold or range | if / elif / else |
| Multiple unrelated Boolean conditions | if / elif / else |
| Simple comparison with constants | Either; choose readability |
| Command/status routing | match-case or dispatch dictionary |
| Destructure lists, tuples, mappings or objects | match-case |
| Python earlier than 3.10 | if / elif / else |
| Several guarded patterns | match-case where this remains clear |

### 1. Why do we need match-case if if-else already exists?

Both control execution. if evaluates conditions; match examines a subject against patterns and can bind extracted values. Match is particularly expressive when dispatching on predefined variants or structured messages. It is not a replacement for ordinary Boolean logic. Choose the most maintainable form.

### 2. Is match-case the same as switch-case in other languages?

No. Python's match is structural pattern matching. It supports literal and OR patterns, captures, mapping/sequence/class patterns, and optional guards. It has no C-style fallthrough and does not require break.

### 3. Is match-case always faster?

No. Performance depends on the concrete code, interpreter and input. Use benchmarking when performance actually matters; choose clarity first.

### 4. When should I use if alone?

When an action is conditional and no alternative action is needed. Example: alert only on a threshold breach.

### 5. What happens when if is false without else?

Its body is skipped and execution continues after the statement.

### 6. What is elif?

It checks an additional condition when all preceding conditions in that chain were false. There may be zero or more elif clauses.

### 7. Can more than one branch of an if-elif-else chain execute?

No, only the first truthy branch executes in a normal pass. Separate independent if statements can both execute.

### 8. Is else mandatory?

No. If no condition is truthy, an if/elif chain without else does nothing.

### 9. Why does ordering matter?

Overlapping conditions may both be true. For CPU thresholds, check >=90 before >=80 to avoid labelling a critical value as warning.

### 10. How are indented blocks defined?

A compound statement's header ends with a colon. Indentation identifies its body. Use four spaces per level and align elif/else with if.

### 11. What is truthiness?

Values are evaluated in a Boolean context. False, None, zero and empty containers are falsy. Nonempty strings are truthy, including "False".

### 12. What is short-circuit evaluation?

and skips its right operand when the left is falsy; or skips it when the left is truthy. This can prevent unnecessary calls or division by zero.

### 13. How do you reduce nested conditionals?

Use clear Boolean expressions, guard clauses with early returns, and focused helper functions. Avoid deep nesting when simpler structure communicates the same policy.

### 14. What is the conditional (ternary) expression?

It chooses between two values: value_if_true if condition else value_if_false. Use it for concise value selection, not complicated side effects.

### 15. Which Python version introduced match-case?

Python 3.10. match and case are context-sensitive soft keywords.

### 16. What does case _ mean?

It is a wildcard pattern that matches any subject. An unguarded wildcard should be last.

### 17. What happens if no case matches and there is no wildcard?

No case body executes; execution continues after the match statement.

### 18. How do you match multiple values in one case?

Use an OR pattern such as case "start" | "restart":. It is pattern syntax, not a Boolean expression.

### 19. What is a guard?

An if expression after a pattern, for example case value if value >= 90:. It is evaluated after the pattern matches; if false, later cases may be tried.

### 20. Why is case running: different from case "running":?

running without quotes is a capture pattern and binds the subject; "running" is a literal string pattern. A bare unguarded capture matches anything, making following cases unreachable. Use a literal or qualified constant for comparison.

### 21. Can match extract data from dictionaries?

Yes. A mapping pattern can require specified keys and match or bind their values. Additional keys usually do not prevent matching. Validate required types and application rules separately.

### 22. Is match-case a good choice for CPU ranges?

Usually no: if/elif/else directly expresses thresholds. Match guards can do the same but offer little benefit for pure range checks.

### 23. How could you choose between if/elif, match and dictionary dispatch?

Use if for logic and comparisons, match for structured variants and dictionary dispatch when mapping simple keys to values or known handlers is clearer. Never evaluate untrusted text as code.

### 24. Can I use if and match together?

Yes. Match can select an event shape, then if can validate its environment or authorization-related business rules. See the local event-router project.

### 25. How would you restrict EC2 types in a CLI?

Check the argument count, normalize the requested instance type and compare it with an explicit policy allowlist. Return nonzero on rejection. Do not confuse an organization policy with actual AWS account Free Tier benefits or claim that a resource was created without a successful API call.

## Official references

- [Control flow and match statement](https://docs.python.org/3.13/tutorial/controlflow.html)
- [Match specification](https://docs.python.org/3.13/reference/compound_stmts.html#the-match-statement)
- [PEP 636 — Structural Pattern Matching tutorial](https://peps.python.org/pep-0636/)
- [PEP 8](https://peps.python.org/pep-0008/)
