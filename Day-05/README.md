# Day 05 — Command-Line Arguments and Environment Variables in Python

> **Course:** Python for DevOps & MLOps  
> **Level:** Beginner to Intermediate  
> **Suggested duration:** 2–3 hours  
> **Prerequisites:** Variables, functions, modules and basic exception handling  
> **Python version:** 3.12 or 3.13

## Learning objectives

- Understand why runtime configuration is preferable to hardcoding environment-specific values.
- Accept command-line arguments through the standard-library `sys` module.
- Build a reliable command-line interface using `argparse`.
- Set, access, validate and remove environment variables.
- Use environment variables on Linux, macOS and Windows.
- Understand configuration precedence, exit codes and safe credential management.
- Build reusable automation scripts for DevOps, CI/CD and MLOps.

---

## 1. Why do we need runtime configuration?

A DevOps engineer often writes scripts that run in multiple environments, such as development, staging and production. The script's logic may be identical, but its inputs can change.

Consider a calculator:

```python
num1 = 10
num2 = 5

print(num1 + num2)
```

This program works. However, changing the operands requires editing the source code.

Consider a cloud automation script with an AWS region, server name and deployment environment written directly into the code. Running it for a different environment would require source edits, which makes consistent releases harder to manage.

A better approach is to separate **application logic** from **runtime configuration**.

| Configuration mechanism | Best suited for | Example |
| --- | --- | --- |
| Command-line arguments | Inputs that change with each invocation | Resource name, operation, dry-run flag |
| Environment variables | Configuration injected by the execution environment | Environment, region, database host |
| Configuration files | Structured or larger sets of settings | YAML, JSON or TOML |
| Secret manager | Credentials and other sensitive values | Database password, API token |
| Code constants | Stable rules or safe defaults | Supported operations, default timeout |

Hardcoding is not always wrong. Stable constants are useful. Avoid hardcoding sensitive values, credentials and settings that differ between deployments.

---

## 2. What are command-line arguments?

Command-line arguments are values supplied to a program when it is launched from a terminal or another process.

For example, AWS CLI accepts an operation and options:

```bash
aws ec2 describe-instances --region ap-south-1
```

Azure CLI also supports command-line arguments:

```bash
az vm list --resource-group dev-rg
```

The commands above are examples of CLI syntax; running them against an account requires appropriate authentication and permissions.

Python scripts can expose similar interfaces. Unlike the `input()` function, command-line arguments can be supplied without waiting for interactive input, making them especially useful for Jenkins, GitHub Actions, scheduled jobs and other automated workflows.

## 3. The sys module

The `sys` module is part of Python's standard library. It exposes information about the interpreter and its execution, including:

| Attribute / function | Purpose |
| --- | --- |
| `sys.argv` | List of arguments passed to the script |
| `sys.executable` | Path to the Python executable (when available) |
| `sys.version` | Interpreter version information |
| `sys.stdout` | Standard output stream |
| `sys.stderr` | Standard error stream |
| `sys.exit()` | Request termination with an exit status |

No pip installation is required for sys, os or argparse.

### 3.1 Understanding sys.argv

Create `arguments.py`.

```python
import sys

print("Arguments:", sys.argv)
print("Total entries:", len(sys.argv))
```

Execute:

```bash
python3 arguments.py 10 add 5
```

**Expected output:**

```text
Arguments: ['arguments.py', '10', 'add', '5']
Total entries: 4
```

| Index | Value | Meaning |
| --- | --- | --- |
| sys.argv[0] | arguments.py | Script invocation name/path in this example |
| sys.argv[1] | 10 | First argument |
| sys.argv[2] | add | Second argument |
| sys.argv[3] | 5 | Third argument |

The executable name python3 is not one of these entries. The first entry is normally the script name or path in direct script execution.

Every element in sys.argv is a string. Even when you provide a number, convert it explicitly when numerical operations are needed.

> Throughout the lesson, commands use python3 on Linux/macOS. On Windows, use your verified python command or Python launcher. If a virtual environment is active, python normally resolves to its interpreter.

### 3.2 Quoted arguments

```bash
python3 arguments.py "web server 01" ap-south-1
```

The quoted name is passed as one argument. Without quotes, the shell may split it into several arguments.

### 3.3 Validate argument count before indexing

Create `server_info.py`:

```python
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print(
            "Usage: python server_info.py <server_name> <region>",
            file=sys.stderr,
        )
        return 2

    server_name = sys.argv[1]
    region = sys.argv[2]

    print(f"Server: {server_name}")
    print(f"Region: {region}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Run:

```bash
python3 server_info.py web01 ap-south-1
```

**Output:**

```text
Server: web01
Region: ap-south-1
```

Validating the number of arguments avoids an IndexError when required arguments are missing.

---

## 4. Project 01: Command-line calculator using sys.argv

### Requirement

Accept two numbers and an operation through command-line arguments. Support addition, subtraction, multiplication and division, without editing the source code between invocations.

Create `calculator.py`.

```python
import math
import sys


def add(num1: float, num2: float) -> float:
    return num1 + num2


def sub(num1: float, num2: float) -> float:
    return num1 - num2


def mul(num1: float, num2: float) -> float:
    return num1 * num2


def div(num1: float, num2: float) -> float:
    if num2 == 0:
        raise ValueError("Cannot divide by zero")
    return num1 / num2


def main() -> int:
    if len(sys.argv) != 4:
        print(
            "Usage: python calculator.py <num1> <add|sub|mul|div> <num2>",
            file=sys.stderr,
        )
        return 2

    try:
        num1 = float(sys.argv[1])
        operation = sys.argv[2]
        num2 = float(sys.argv[3])

        if not math.isfinite(num1) or not math.isfinite(num2):
            raise ValueError("Operands must be finite numbers")

        if operation == "add":
            result = add(num1, num2)
        elif operation == "sub":
            result = sub(num1, num2)
        elif operation == "mul":
            result = mul(num1, num2)
        elif operation == "div":
            result = div(num1, num2)
        else:
            raise ValueError("Use add, sub, mul or div")

        if not math.isfinite(result):
            raise ValueError("Result is outside the finite float range")
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print("Result:", result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### Execute the calculator

```bash
python3 calculator.py 10 add 5
python3 calculator.py 10 sub 5
python3 calculator.py 10 mul 5
python3 calculator.py 10 div 5
```

| Command arguments | Expected result |
| --- | --- |
| 10 add 5 | Result: 15.0 |
| 10 sub 5 | Result: 5.0 |
| 10 mul 5 | Result: 50.0 |
| 10 div 5 | Result: 2.0 |

### Test invalid inputs

```bash
python3 calculator.py 10 div 0
python3 calculator.py ten add 5
python3 calculator.py 10 power 5
python3 calculator.py 10 add
```

The script displays errors instead of producing an unhandled exception or falsely reporting success.

### Why return an exit code?

| Exit code | Meaning in these examples |
| --- | --- |
| 0 | Successful completion |
| 1 | General application/configuration failure |
| 2 | Invalid command-line usage or input |

Nonzero codes indicate failure; specific meanings are conventions chosen by a program.

Bash and Zsh:

```bash
python3 calculator.py 10 div 0
echo $?
```

PowerShell:

```powershell
python calculator.py 10 div 0
$LASTEXITCODE
```

Both examples report 2 when the script is invoked with invalid division. A CI/CD system can use the process status to decide whether a step failed. Print diagnostics to stderr and successful output to stdout.

---

## 5. Production-friendly CLI with argparse

Manual sys.argv parsing is useful for learning, but grows cumbersome when applications need optional flags, help text, valid choices and typed inputs.

Python's standard-library argparse module provides these features.

### sys.argv vs argparse

| Feature | sys.argv directly | argparse |
| --- | --- | --- |
| Access raw argument values | Yes | Yes, via parsed arguments |
| Type conversion | Manual | Supported through type |
| Required argument validation | Manual | Built in |
| Allowed values | Manual | choices |
| Help and usage text | Manual | Generated automatically |
| Optional flags and defaults | Manual | Built in |
| Recommended usage | Small educational scripts | Most basic production CLIs |

### Project 02: Calculator using argparse

Save `calculator_cli.py` beside the earlier calculator.py file. Reuse the functions rather than rewriting the arithmetic.

```python
import argparse
import math
import sys

from calculator import add, div, mul, sub


def finite_number(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("Expected a number") from None

    if not math.isfinite(value):
        raise argparse.ArgumentTypeError("Expected a finite number")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Perform arithmetic from the command line."
    )
    parser.add_argument("num1", type=finite_number)
    parser.add_argument("operation", choices=("add", "sub", "mul", "div"))
    parser.add_argument("num2", type=finite_number)

    args = parser.parse_args()
    operations = {"add": add, "sub": sub, "mul": mul, "div": div}

    try:
        result = operations[args.operation](args.num1, args.num2)
        if not math.isfinite(result):
            raise ValueError("Result is outside the finite float range")
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Result: {result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Run:

```bash
python3 calculator_cli.py --help
python3 calculator_cli.py 10 add 5
python3 calculator_cli.py 10 div 0
```

Argparse automatically supplies help, rejects missing arguments and reports invalid operations. The logic is imported from the previous module, providing another example of modular programming.

### Positional arguments vs options

| Kind | Example | Description |
| --- | --- | --- |
| Positional argument | web01 | Position identifies its meaning |
| Required named option | --name web01 | An explicitly named required value |
| Optional named option | --region ap-south-1 | Configurable value that may have a default |
| Boolean flag | --dry-run | Enables a behavior without requiring a value |

Do not use type=bool to parse text flags: bool("False") evaluates to True. Use action="store_true", argparse.BooleanOptionalAction, or explicit validation when appropriate.

---

## 6. What is an environment variable?

An environment variable is a named string value provided to a process by its execution environment.

A child process normally inherits environment values from its parent process. When a terminal starts Python, exported variables are available to that interpreter.

```text
Terminal / CI runner
    |
    | APP_ENV=dev, APP_REGION=ap-south-1
    v
Python process
    |
    | reads values through os.getenv()
    v
Application configuration
```

Environment variables are widely used for configuration injected by Docker, Kubernetes, Jenkins, GitHub Actions and cloud services.

### Common examples

| Variable | Purpose |
| --- | --- |
| PATH | Directories used to find executables |
| HOME | User home directory on many Unix-like systems |
| APP_ENV | Application deployment environment (custom convention) |
| APP_REGION | Application region (custom convention) |
| DB_HOST | Database hostname |
| DB_PORT | Database port |
| DB_PASSWORD | Password supplied securely at runtime when appropriate |
| API_TOKEN | API authentication token |

The application-specific variable names are conventions chosen by the developer, not Python-reserved names. Use uppercase snake_case names and an application-specific prefix where helpful.

Environment values are strings. They are not automatically encrypted, and their formats are not automatically validated.

---

## 7. Set environment variables

These examples use non-sensitive values and affect the current shell session and processes it launches.

### Linux/macOS (Bash or Zsh)

```bash
export APP_ENV="dev"
export APP_REGION="ap-south-1"
export APP_PORT="8080"

# Display only non-sensitive configuration
printf '%s\n' "$APP_ENV"

# Run a command with a one-time override
APP_ENV="staging" python3 read_env.py

# Remove a variable from the current shell
unset APP_ENV
```

Do not put spaces around = in shell assignments. Re-export APP_ENV before doing later examples if you removed it.

### Windows PowerShell

```powershell
$env:APP_ENV = "dev"
$env:APP_REGION = "ap-south-1"
$env:APP_PORT = "8080"

# Display non-sensitive configuration
$env:APP_ENV

# Remove the value
Remove-Item Env:APP_ENV
```

### Windows Command Prompt (CMD)

```bat
set "APP_ENV=dev"
set "APP_REGION=ap-south-1"
set "APP_PORT=8080"

echo %APP_ENV%

REM Remove the variable
set "APP_ENV="
```

These examples do not persist settings to every future terminal. For production deployments, manage configuration using the application's deployment or orchestration mechanism. Avoid persisting secrets in shell profiles.

---

## 8. Read environment variables in Python using os

Python's standard-library os module provides several ways to access environment values.

### 8.1 os.getenv()

Create `read_env.py`.

```python
import os

environment = os.getenv("APP_ENV", "dev")
region = os.getenv("APP_REGION", "ap-south-1")

print(f"Environment: {environment}")
print(f"Region: {region}")
```

After setting the example values, run:

```bash
python3 read_env.py
```

**Output:**

```text
Environment: dev
Region: ap-south-1
```

When the variable is absent, os.getenv(name) returns None. Supplying a second argument provides a default for an absent variable, not an existing empty string.

### 8.2 os.getenv() vs os.environ

| Method | Missing key behavior | Suitable use |
| --- | --- | --- |
| os.getenv("APP_ENV") | Returns None | Optional setting |
| os.getenv("APP_ENV", "dev") | Returns "dev" | Safe default |
| os.environ.get("APP_ENV") | Returns None | Optional lookup |
| os.environ["APP_ENV"] | Raises KeyError | Required setting when error is handled |

### 8.3 Set or remove an environment variable in Python

```python
import os

os.environ["DEMO_ENV"] = "staging"
print(os.getenv("DEMO_ENV"))

os.environ.pop("DEMO_ENV", None)
print(os.getenv("DEMO_ENV"))
```

**Output:**

```text
staging
None
```

This changes the current Python process environment (and normally its future child processes), not the parent terminal or unrelated processes. Do not assume it updates the whole machine.

### 8.4 Convert environment values to the correct type

Create `read_port.py`.

```python
import os
import sys


def main() -> int:
    raw_port = os.getenv("APP_PORT", "8080")

    try:
        port = int(raw_port)
        if not 1 <= port <= 65535:
            raise ValueError
    except ValueError:
        print("APP_PORT must be an integer from 1 to 65535", file=sys.stderr)
        return 1

    print(f"Application port: {port}")
    print(f"Data type: {type(port).__name__}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Run with a valid value:

```bash
APP_PORT=8080 python3 read_port.py
```

**Output:**

```text
Application port: 8080
Data type: int
```

Try APP_PORT=invalid and APP_PORT=70000 to verify that the program exits with code 1.

### 8.5 Parse Boolean environment values

```python
import os

raw_value = os.getenv("DEBUG_ENABLED", "false").strip().lower()

if raw_value in {"true", "1", "yes"}:
    debug_enabled = True
elif raw_value in {"false", "0", "no"}:
    debug_enabled = False
else:
    raise ValueError("DEBUG_ENABLED must be true or false")

print(f"Debug enabled: {debug_enabled}")
```

Avoid bool(os.getenv("DEBUG_ENABLED")), because every non-empty string, including "false", is truthy.

---

## 9. Sensitive data and credential management

A common mistake is storing database passwords, API keys and AWS credentials directly in source code. Another mistake is printing a password after reading it from an environment variable.

Environment variables can be used as a delivery mechanism, but they are not a secret vault. Values may be exposed through inherited process environments, debugging, logs, deployment inspection or crash dumps depending on the system and permissions.

### Do not do this

```text
print(os.getenv("DB_PASSWORD"))
print(os.environ)
```

Do not put a real password in a command-line argument, shell command history, Git repository, Docker image or CI/CD logs. Do not print even a masked version unnecessarily.

### Safe practice: Check if required configuration exists

Create `check_secret.py`. This script checks presence without displaying the credential or connecting to a service.

```python
import os
import sys


def main() -> int:
    password = os.getenv("DB_PASSWORD")

    if not password:
        print("Missing required configuration: DB_PASSWORD", file=sys.stderr)
        return 1

    print("Required database credential is configured.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

For classroom testing only, use a dummy value in Bash/Zsh:

```bash
export DB_PASSWORD="demo-placeholder-not-a-real-secret"
python3 check_secret.py
unset DB_PASSWORD
```

In PowerShell:

```powershell
$env:DB_PASSWORD = "demo-placeholder-not-a-real-secret"
python check_secret.py
Remove-Item Env:DB_PASSWORD
```

**Expected output:**

```text
Required database credential is configured.
```

This does not verify whether a password is correct. It verifies only that a nonempty value exists.

For an interactive tool, the standard-library getpass module can prompt for a secret without normal terminal echo. It can warn and fall back to visible input if hidden input is unavailable; use it only in an appropriate interactive terminal. Unattended CI/CD jobs should use approved secret injection or identity mechanisms.

### AWS credential best practices

Boto3 can obtain credentials through its documented credential provider chain. Relevant environment variable names include AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and AWS_SESSION_TOKEN for temporary session credentials. Do not hardcode real access keys or unnecessarily pass them explicitly to boto3.client().

Prefer:

| Environment | Recommended approach |
| --- | --- |
| Developer workstation | AWS IAM Identity Center or an approved federated profile |
| EC2 | Instance profile / IAM role |
| Lambda | Lambda execution role |
| EKS | EKS Pod Identity or IAM roles for service accounts, as configured |
| GitHub Actions | OIDC federation and a scoped IAM role |
| Database credentials | AWS Secrets Manager with controlled access and rotation |

Use only the permissions required for the task. Follow organizational standards for retrieving secrets, caching, rotation, auditing and cleanup. If a secret is exposed, revoke or rotate it and investigate the exposure; merely deleting it from code is not enough.

---

## 10. Using .env files for local development (optional)

A .env file stores development configuration as key-value text. A normal Python interpreter does not automatically load it. The third-party python-dotenv package can load values into the process environment.

Install it inside the project's virtual environment:

```bash
python -m pip install python-dotenv
```

Commit a safe example file named `.env.example`:

```dotenv
APP_ENV=dev
APP_REGION=ap-south-1
APP_PORT=8080
DB_HOST=localhost
DB_PASSWORD=
```

Create a separate local .env file from the template. Use dummy credentials for this lab.

**dotenv_demo.py**:

```python
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(
    dotenv_path=Path(__file__).resolve().parent / ".env",
    override=False,
)

print(os.getenv("APP_ENV", "dev"))
```

With override=False, an existing process environment value takes precedence over the .env file value.

Add these entries to .gitignore:

```gitignore
.venv/
__pycache__/
.env
.env.*
!.env.example
```

A .gitignore file cannot remove a secret that is already tracked or committed. Never commit real secret values to the example file. Restrict access to local files, and do not treat .env files as encrypted storage. Prefer managed secret delivery for real deployments.

---

## 11. Project 03: DevOps deployment configuration CLI

### Scenario

Create a reusable deployment command that accepts a service name, reads deployment settings from environment variables and supports CLI overrides. It prints a plan only; it does not deploy, modify infrastructure or require cloud credentials.

For this demonstration, define the following configuration precedence:

```text
Explicit CLI options
        |
        v
Environment variables
        |
        v
Safe application defaults
```

This is a policy implemented by the application, not automatic Python behavior. Required credentials should have no insecure fallback.

Create `deployment_cli.py`:

```python
import argparse
import os
import sys

ALLOWED_ENVIRONMENTS = ("dev", "staging", "production")
DEFAULT_REGION = "ap-south-1"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Display a deployment plan without making changes."
    )
    parser.add_argument("--name", required=True, help="Service name")
    parser.add_argument("--env", choices=ALLOWED_ENVIRONMENTS)
    parser.add_argument("--region", help="Deployment region")
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Display additional non-sensitive details",
    )
    args = parser.parse_args()

    environment = (
        args.env if args.env is not None else os.getenv("APP_ENV", "dev")
    )
    region = (
        args.region
        if args.region is not None
        else os.getenv("APP_REGION", DEFAULT_REGION)
    )

    if environment not in ALLOWED_ENVIRONMENTS:
        print("APP_ENV must be dev, staging or production", file=sys.stderr)
        return 1

    if not args.name.strip() or not region.strip():
        print("Service name and region must not be empty", file=sys.stderr)
        return 1

    print("Mode: plan only")
    print(f"Service: {args.name}")
    print(f"Environment: {environment}")
    print(f"Region: {region}")

    if args.verbose:
        print("No infrastructure changes will be made.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### Run with environment variables

```bash
export APP_ENV="dev"
export APP_REGION="ap-south-1"

python3 deployment_cli.py --name api
```

**Output:**

```text
Mode: plan only
Service: api
Environment: dev
Region: ap-south-1
```

### Override configuration with command-line arguments

```bash
python3 deployment_cli.py --name api --env staging --region us-east-1 --verbose
```

**Output:**

```text
Mode: plan only
Service: api
Environment: staging
Region: us-east-1
No infrastructure changes will be made.
```

This demonstrates how the same program can be reused across environments without changing source code. The region is checked only for a nonblank value; a real AWS deployment would also validate region and account, authorization, resource identifiers, and the deployment plan before executing changes.

## 12. Where these concepts are used in DevOps and MLOps

| Technology | Typical configuration approach |
| --- | --- |
| Docker | Runtime environment configuration; use appropriate secret delivery rather than embedding secrets in images |
| Kubernetes | ConfigMaps for non-secret configuration; Secrets or external secret-store integrations for sensitive data |
| Jenkins | Parameters for user inputs; managed credentials for authorized secret access |
| GitHub Actions | Workflow inputs, variables, secrets and OIDC-based cloud authentication |
| Terraform | Input variables and TF_VAR_ environment variables; protect sensitive state and plan outputs |
| AWS Lambda | Runtime configuration and execution roles; managed secrets for credentials |
| ML pipelines | CLI arguments for training parameters and environment configuration for service endpoints |

Kubernetes Secrets are not protected merely because a value is base64-encoded. Configure access restrictions, encryption at rest and appropriate secret management. Prefer short-lived identities where available.

---

## 13. Best practices checklist

- Use sys.argv for small demonstrations; prefer argparse for structured CLI tools.
- Validate required arguments, allowed values, data types and numeric ranges.
- Keep functions reusable and separate parsing from application logic.
- Use a main function and an if __name__ == "__main__" guard.
- Use nonzero exit status for failures and send diagnostics to stderr.
- Define configuration precedence explicitly and validate all sources.
- Use uppercase snake_case for environment variable names.
- Provide safe defaults only for optional, non-sensitive settings.
- Fail clearly if required configuration is missing.
- Never print passwords, API tokens, AWS keys or an entire environment.
- Do not commit .env files containing secrets; use safe templates.
- Prefer short-lived credentials, workload identity, least privilege and managed secret stores.
- Test success, invalid input, missing configuration and override behavior before CI/CD integration.
- Follow PEP 8 naming and indentation conventions.

## 14. Suggested repository structure

```text
day-05-cli-env/
├── README.md
├── arguments.py
├── server_info.py
├── calculator.py
├── calculator_cli.py
├── read_env.py
├── read_port.py
├── check_secret.py
├── dotenv_demo.py
├── deployment_cli.py
├── .env.example
└── .gitignore
```

Create the example files using the code in this lesson. All examples except dotenv_demo.py use only the standard library.

## 15. Hands-on assignments

1. Print the arguments passed to your Python script and count them.
2. Accept a server name, environment and port from the terminal.
3. Extend the calculator with modulus and exponentiation.
4. Add an optional --verbose flag to the argparse calculator.
5. Read a region and deployment environment using os.getenv().
6. Validate APP_PORT and reject missing or invalid values where appropriate.
7. Check whether a dummy API token is configured without printing it.
8. Demonstrate CLI overrides taking precedence over environment configuration.
9. Create a local .env.example and .gitignore without including any real credentials.
10. Test invalid calculator arguments and inspect the exit status.

## 16. Interview questions

1. What are command-line arguments in Python?
2. What does sys.argv[0] represent when invoking a script?
3. Why are command-line argument values strings?
4. How do you validate the number of arguments?
5. What is the difference between input() and command-line arguments?
6. What is the difference between sys.argv and argparse?
7. What is the difference between positional arguments and named options?
8. What is an exit code? How is it useful in CI/CD?
9. What is an environment variable?
10. What is the difference between os.getenv() and os.environ["KEY"]?
11. How do you handle a missing environment variable?
12. How do you convert an environment variable into an integer or Boolean?
13. Does modifying os.environ change the parent shell?
14. What is a .env file? Does Python automatically load it?
15. Are environment variables a secure secret storage mechanism?
16. How would you provide credentials to Python running on AWS?
17. What happens when both CLI options and environment variables define a setting?
18. Why should sensitive values never be passed as ordinary CLI arguments or printed in logs?

## Official documentation

- [Python sys module and sys.argv](https://docs.python.org/3.13/library/sys.html#sys.argv)
- [Python argparse](https://docs.python.org/3.13/library/argparse.html)
- [Argparse tutorial](https://docs.python.org/3.13/howto/argparse.html)
- [Python os.getenv and os.environ](https://docs.python.org/3.13/library/os.html#os.getenv)
- [Python getpass](https://docs.python.org/3.13/library/getpass.html)
- [PowerShell environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)
- [python-dotenv documentation](https://bbc2.github.io/python-dotenv/)
- [Boto3 credential provider chain](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/credentials.html)
- [AWS Secrets Manager best practices](https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html)
- [Kubernetes Secrets good practices](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)
- [PEP 8 coding standards](https://peps.python.org/pep-0008/)

---

**Key takeaway:** Command-line arguments communicate what a program should do, environment variables supply runtime configuration, and proper secret management protects credentials. Keep the same reusable application logic across environments without hardcoding sensitive or deployment-specific values.
