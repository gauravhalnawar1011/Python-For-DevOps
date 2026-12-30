# Day 04 — Functions, Modules, Packages and Virtual Environments

> **Course:** Python for DevOps & MLOps  
> **Level:** Beginner to Intermediate  
> **Suggested duration:** 3–4 hours  
> **Prerequisites:** Variables, data types, operators and basic conditions  
> **Python version:** 3.12 or 3.13

## Learning objectives

- Write reusable functions using parameters, arguments and return values.
- Organize Python programs into modules and packages.
- Understand the difference between a module, package, library and distribution.
- Discover and install dependencies from PyPI using pip.
- Create project-specific Python virtual environments on Windows, Linux and macOS.
- Apply modular programming to real-world DevOps automation.

## 1. Why do we need functions?

As a DevOps engineer, you may need to perform the same operation multiple times: create resources, check application health, calculate utilization or process API responses. Rewriting the same logic increases duplication and makes maintenance difficult.

Consider a simple calculator without functions.

```python
num1 = 10
num2 = 5

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
```

**Output:**

```text
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
```

This code is perfectly acceptable for a small, one-time calculation. However, if different parts of a larger application need these calculations, copying the operations repeatedly becomes difficult to maintain. Functions provide reusable building blocks.

## 2. What is a function?

A function is a named, callable block of code that performs a particular operation. It can receive inputs, execute logic and return a result.

### Syntax

```text
def function_name(parameters):
    statements
    return result
```

- `def`: Keyword used to define a function.
- Function name: Describes what the function does.
- Parameters: Names representing input values.
- Function body: Indented statements containing the logic.
- `return`: Optionally sends a result back to the caller.
- Function call: Executes the function using its name and parentheses.

> **PEP 8 indentation:** Use four spaces per indentation level, not literal tab characters. Configure your editor to insert four spaces when you press Tab. Never mix tabs and spaces.

### 2.1 Function without parameters

```python
def greet():
    print("Welcome to Python for DevOps")


greet()
```

**Output:** `Welcome to Python for DevOps`

Defining the function does not execute its body. The call `greet()` executes it.

### 2.2 Calculator using global variables — introductory approach

```python
num1 = 10
num2 = 10


def add():
    print(num1 + num2)


def subtract():
    print(num1 - num2)


def multiply():
    print(num1 * num2)


add()
subtract()
multiply()
```

**Output:**

```text
20
0
100
```

The functions reuse the module-level variables. This works, but they depend on values that are defined outside them. For reusable code, pass the required inputs explicitly.

### 2.3 Functions with parameters and arguments

```python
def add(num1, num2):
    print(num1 + num2)


add(5, 10)
add(20, 30)
```

**Output:**

```text
15
50
```

| Term | Example | Meaning |
| --- | --- | --- |
| Parameter | `num1, num2` | Names declared in the function definition |
| Argument | `5, 10` | Values provided when calling the function |

We can invoke the same function with different inputs without rewriting its internal logic.

## 3. The return keyword

Printing a value and returning a value are different operations.

### Function using print()

```python
def add(num1, num2):
    print(num1 + num2)


result = add(10, 5)
print("Returned value:", result)
```

**Output:**

```text
15
Returned value: None
```

A function without an explicit return value returns `None`. Printing displays a result, but does not make the displayed value available to the caller.

### Function using return

```python
def add(num1, num2):
    return num1 + num2


result = add(10, 5)

print("Result:", result)
print("Double:", result * 2)
```

**Output:**

```text
Result: 15
Double: 30
```

| print() | return |
| --- | --- |
| Displays information | Gives a value back to the caller |
| Does not return the displayed value | Allows the result to be stored or passed to another function |
| Useful for demonstrations and output | Useful for reusable calculations and business logic |

A function stops executing when it reaches a return statement. In production, keep reusable calculations independent of terminal output whenever practical.

## 4. Practical project: Reusable calculator

Create `calculator.py`.

```python
def add(num1: float, num2: float) -> float:
    """Return the sum of two numbers."""
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """Return the difference between two numbers."""
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """Return the product of two numbers."""
    return num1 * num2


def divide(num1: float, num2: float) -> float:
    """Return the quotient, rejecting division by zero."""
    if num2 == 0:
        raise ValueError("The divisor must not be zero")

    return num1 / num2


def main() -> None:
    num1 = 10
    num2 = 5

    print("Addition:", add(num1, num2))
    print("Subtraction:", subtract(num1, num2))
    print("Multiplication:", multiply(num1, num2))
    print("Division:", divide(num1, num2))


if __name__ == "__main__":
    main()
```

Run:

```bash
python3 calculator.py
```

Expected output:

```text
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
```

Type hints describe intended input and output types; Python does not enforce them automatically.

### Optional: Accept user input

After saving the calculator above, create `interactive_calculator.py` in the same directory.

```python
from calculator import add, divide, multiply, subtract


def main() -> None:
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        print("Addition:", add(first, second))
        print("Subtraction:", subtract(first, second))
        print("Multiplication:", multiply(first, second))
        print("Division:", divide(first, second))
    except ValueError as exc:
        print(f"Invalid input: {exc}")


if __name__ == "__main__":
    main()
```

Run `python3 interactive_calculator.py` and enter 10 and 5. The program also handles non-numeric input and division by zero.

## 5. Types of function arguments

### Positional and keyword arguments

```python
def show_server(name, region):
    return f"{name} is deployed in {region}"


print(show_server("web01", "ap-south-1"))
print(show_server(region="ap-south-1", name="web01"))
```

Both calls produce `web01 is deployed in ap-south-1`.

### Default arguments

```python
def show_endpoint(host, port=443):
    return f"{host}:{port}"


print(show_endpoint("api.example.com"))
print(show_endpoint("api.example.com", 8080))
```

**Output:**

```text
api.example.com:443
api.example.com:8080
```

### Variable-length arguments

```python
def total_instances(*counts):
    return sum(counts)


def describe_resource(**tags):
    return tags


print(total_instances(2, 3, 5))
print(describe_resource(environment="dev", team="platform"))
```

**Output:**

```text
10
{'environment': 'dev', 'team': 'platform'}
```

`*args` gathers extra positional arguments into a tuple. `**kwargs` gathers extra keyword arguments into a dictionary. The names args and kwargs are conventions, not requirements.

### Mutable default arguments: common mistake

Default argument objects are evaluated when the function is defined, not each time it is called. Avoid using a mutable list or dictionary directly as a default.

```python
def add_server(name, servers=None):
    if servers is None:
        servers = []

    servers.append(name)
    return servers


print(add_server("web01"))
print(add_server("db01"))
```

**Output:**

```text
['web01']
['db01']
```

When a caller passes an existing list, this function intentionally modifies that list.

## 6. Advantages of functions

| Advantage | Why it matters |
| --- | --- |
| Reusability | Use shared logic with different inputs. |
| Readability | Function names explain the purpose of code. |
| Modularity | Break larger problems into smaller components. |
| Testability | Verify individual operations independently. |
| Debugging | Narrow down failures to specific operations. |
| Maintainability | Change a shared implementation in one place. |

Do not create unnecessary functions just for the sake of modularity. A function should have a focused responsibility and a clear name.

### DevOps example: AWS resource creation

Consider two responsibilities:

- Create an S3 bucket.
- Launch an EC2 instance.

These are separate operations, so use separate functions. First practice with a safe simulation that performs no AWS API calls.

```python
def create_s3_plan(bucket_name, region):
    return {
        "service": "s3",
        "operation": "create_bucket",
        "bucket": bucket_name,
        "region": region,
    }


def create_ec2_plan(instance_type, region):
    return {
        "service": "ec2",
        "operation": "run_instances",
        "instance_type": instance_type,
        "region": region,
    }


print(create_s3_plan("example-training-bucket", "ap-south-1"))
print(create_ec2_plan("t3.micro", "ap-south-1"))
```

These functions return request plans, which can be logged, validated or passed to another function. No cloud resources are created.

### How this translates to Boto3

Boto3 is the AWS SDK for Python. The following functions show how separate operations map to AWS APIs. They accept configured SDK clients instead of creating hidden global clients.

```python
def create_s3_bucket(s3_client, bucket_name, region):
    request = {"Bucket": bucket_name}

    if region != "us-east-1":
        request["CreateBucketConfiguration"] = {
            "LocationConstraint": region
        }

    return s3_client.create_bucket(**request)


def launch_ec2_instance(
    ec2_client, ami_id, subnet_id, security_group_id, request_token
):
    response = ec2_client.run_instances(
        ImageId=ami_id,
        InstanceType="t3.micro",
        MinCount=1,
        MaxCount=1,
        SubnetId=subnet_id,
        SecurityGroupIds=[security_group_id],
        ClientToken=request_token,
        MetadataOptions={"HttpTokens": "required"},
    )
    return response["Instances"][0]["InstanceId"]
```

This is intentionally a definitions-only example, not a ready-to-run cloud deployment. Calling these functions with real clients may create billable resources. In a later AWS lab, create the clients with Boto3 using an authorized IAM role/profile, supply valid region-specific resource IDs, choose a private subnet and appropriate security group, and use unique bucket names. Reuse the same EC2 request token when retrying the same request. Review permissions, encryption, tags, logging, validation, idempotency and cleanup before use. Prefer Terraform or CloudFormation for managing durable infrastructure declaratively.

## 7. What is a module?

A module is a Python unit that can be imported. In beginner projects, a module is usually a single `.py` file containing related functions, classes, variables and statements. Modules can also be implemented in other ways, such as built-in or compiled extension modules.

A module is not limited to a collection of functions.

### Practical: Two-file DevOps project

Create the following folder structure:

```text
server-monitor/
├── resource_utils.py
└── main.py
```

**File 1 — resource_utils.py**

```python
def calculate_usage(used_gib: float, total_gib: float) -> float:
    """Calculate utilization as a percentage."""
    if total_gib <= 0:
        raise ValueError("Total capacity must be positive")

    if used_gib < 0 or used_gib > total_gib:
        raise ValueError("Used capacity must be within the total")

    return used_gib / total_gib * 100


def health_status(usage: float) -> str:
    """Classify utilization using illustrative thresholds."""
    if usage >= 90:
        return "CRITICAL"
    if usage >= 80:
        return "WARNING"
    return "NORMAL"
```

**File 2 — main.py**

```python
from resource_utils import calculate_usage, health_status


def main() -> None:
    server_name = "web01"
    disk_usage = calculate_usage(85, 100)

    print(f"Server: {server_name}")
    print(f"Disk usage: {disk_usage:.1f}%")
    print(f"Status: {health_status(disk_usage)}")


if __name__ == "__main__":
    main()
```

From the folder, execute:

```bash
python3 main.py
```

**Output:**

```text
Server: web01
Disk usage: 85.0%
Status: WARNING
```

These are illustrative thresholds. Production alerting needs workload-specific policies.

The first module contains reusable logic; the second is responsible for orchestrating and displaying results.

### Import styles

| Syntax | Usage |
| --- | --- |
| `import resource_utils` | Access functions with the module namespace: resource_utils.calculate_usage(...) |
| `from resource_utils import calculate_usage` | Import a specific name |
| `import resource_utils as utils` | Use a shorter module alias |

Avoid wildcard imports (`from module import *`), which obscure where names come from and can create naming conflicts.

### Understanding __name__ and __main__

When a file is executed directly, Python sets its `__name__` to `"__main__"`. When imported, its name reflects the module's import name.

```python
def main():
    print("Run the application")


if __name__ == "__main__":
    main()
```

This guard prevents the application entry point from running merely because another program imports the module. Imports still execute unguarded top-level statements, so avoid API calls or destructive operations at import time.

### Standard-library and third-party modules

| Standard library (included with normal Python installations) | Third-party distributions (install separately) |
| --- | --- |
| os, pathlib — operating system and file operations | boto3 — AWS SDK |
| json, csv — structured data | requests — HTTP requests |
| subprocess — external commands | jira — Jira Python client |
| logging — application logs | kubernetes — Kubernetes client |
| unittest — testing | pandas, scikit-learn — data science and ML |

Avoid naming your scripts `json.py`, `logging.py`, `requests.py` or other names that shadow important imports.

## 8. Packages, libraries and distributions

A package organizes importable modules and subpackages. A regular package normally has an `__init__.py` file. Namespace packages are an advanced exception that can work without it.

A library is reusable code intended to provide functionality to other applications. It may contain one module, several packages or multiple distributions.

A distribution package is an installable release, for example a wheel published to PyPI. Its installation name may differ from its import name.

| Concept | Example |
| --- | --- |
| Function | `calculate_usage()` |
| Module | `resource_utils.py` |
| Import package | `devops_tools` |
| Library | AWS SDK for Python |
| Distribution | `scikit-learn` (installed name), imported as `sklearn` |
| pip | Dependency installer |
| PyPI | Repository of installable Python distributions |
| venv | Tool for creating isolated Python environments |

### Create a simple Python package

```text
devops-project/
├── main.py
└── devops_tools/
    ├── __init__.py
    └── resources.py
```

Create an empty `devops_tools/__init__.py` file.

**devops_tools/resources.py**

```python
def get_resource_name(environment, service):
    return f"{environment}-{service}"
```

**main.py**

```python
from devops_tools.resources import get_resource_name

print(get_resource_name("dev", "api"))
```

From `devops-project/`, run `python3 main.py`.

**Output:** `dev-api`

For production installable projects, learn `pyproject.toml`, package build tools, versioning and automated tests. An importable package in a local directory is not automatically a published distribution.

## 9. What is PyPI? What is pip?

[Python Package Index (PyPI)](https://pypi.org/) hosts public Python distributions. Developers can publish reusable packages there, or use private package indexes for internal software.

pip is a command-line package installer. It resolves and installs Python dependencies from package indexes and other supported sources. It is conceptually similar to using a CLI to retrieve dependencies, but unlike Docker it does not create container images or runtime isolation.

### How do engineers find suitable packages?

1. Check whether Python's standard library already solves the problem.
2. Read the official documentation of the service (AWS, GitHub, Jira or Kubernetes).
3. Search PyPI and review the project's official repository.
4. Verify the exact distribution name, maintainer, license, compatible Python versions and security history.
5. Test the dependency in a virtual environment.

Package popularity alone is not proof of security. Avoid lookalike names and untrusted package sources; never install packages merely because a search result suggests them.

| Requirement | Distribution / tool | Documentation |
| --- | --- | --- |
| AWS APIs | boto3 | [Boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) |
| GitHub API | requests or PyGithub | [GitHub REST API](https://docs.github.com/en/rest) |
| Jira API | requests or jira | [Jira REST APIs](https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/) |
| Kubernetes | kubernetes | [Python client](https://github.com/kubernetes-client/python) |
| Data manipulation | pandas | [Pandas](https://pandas.pydata.org/docs/) |
| Machine learning | scikit-learn | [Scikit-learn](https://scikit-learn.org/stable/) |

### Publishing your own package

The typical workflow is to organize source and tests, define project metadata in `pyproject.toml`, build distribution artifacts, test installation and publish to an approved index. Use [TestPyPI](https://test.pypi.org/) for learning. For real releases, follow [PyPA packaging guidance](https://packaging.python.org/en/latest/tutorials/packaging-projects/) and use secure publishing credentials or trusted publishing. Do not upload internal code or secrets to a public index.

## 10. Install and verify pip

Python installers commonly include pip, but Linux distributions may package it separately. Use the command corresponding to the interpreter you verified.

### Windows (PowerShell)

Install Python from [python.org](https://www.python.org/downloads/windows/) if it is missing.

```powershell
py -3.13 --version
py -3.13 -m pip --version
```

If pip is missing and ensurepip is available:

```powershell
py -3.13 -m ensurepip --upgrade
```

If the Python launcher or install manager is unavailable, use your verified `python` executable instead of `py -3.13`.

### Ubuntu / Debian

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
python3 --version
python3 -m pip --version
```

On Ubuntu 24.04, Python 3.12 is normally the distribution-provided version.

### RHEL 9 (with Python 3.12 packages available)

```bash
sudo dnf install -y python3.12 python3.12-pip
python3.12 --version
python3.12 -m pip --version
```

Python 3.12 is available on suitable RHEL 9 releases (9.4 and later) with the appropriate repositories enabled. Use the version-specific executable, not a replacement of system Python.

### macOS (Homebrew)

Install Homebrew using [brew.sh](https://brew.sh/) if needed.

```bash
brew install python@3.13
python3.13 --version
python3.13 -m pip --version
```

For macOS, use the version-specific interpreter when creating the environment.

Official reference: [pip installation](https://pip.pypa.io/en/stable/installation/).

> Use `python -m pip` inside the virtual environment instead of relying on an ambiguous standalone pip command. Avoid system-wide pip installation of project dependencies, sudo pip, and bypassing externally managed environment protections.

## 11. What is a Python virtual environment?

Imagine two projects running on the same DevOps machine:

| Project | Dependency | Required version (illustrative) |
| --- | --- | --- |
| Jira integration A | jira | 1.2.3 |
| Jira integration B | jira | 1.5.6 |

Installing conflicting versions into one environment can break one project. The version numbers are hypothetical, not installation recommendations.

A virtual environment gives each project its own Python dependency installation. It is not a VM, container, network sandbox or security boundary. Both projects still share the operating system, hardware and base interpreter installation.

```text
Development machine
├── project-a/
│   └── .venv/  (dependencies for project A)
└── project-b/
    └── .venv/  (dependencies for project B)
```

### Workspace vs virtual environment

| Workspace | Virtual environment |
| --- | --- |
| Directory opened in an IDE or editor | Directory containing an isolated Python environment |
| Organizes source, settings and project files | Organizes interpreter access and installed dependencies |
| Can contain several projects | Usually created separately for each independent project |

A VS Code workspace does not automatically create dependency isolation. Select the appropriate virtual environment for each project.

### venv vs virtualenv

- `venv`: Included in modern Python's standard library. On some Linux distributions, install the OS's venv support package first.
- `virtualenv`: Optional third-party tool with additional environment-creation features.
- For this course, use `venv`. No `pip install virtualvenv` command is needed; that is not the correct tool name.

## 12. Create and activate a virtual environment

Use one environment per project. The conventional name is `.venv`.

### Linux (Bash) / macOS (Bash or Zsh)

```bash
mkdir -p devops-project
cd devops-project

python3 -m venv .venv
source .venv/bin/activate
```

If using RHEL or version-specific Homebrew Python, replace the creation command with `python3.12 -m venv .venv` or `python3.13 -m venv .venv` as appropriate.

### Windows (PowerShell)

```powershell
mkdir devops-project
cd devops-project

py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Use the verified interpreter if py is unavailable. If PowerShell blocks activation, use the environment's executable directly without changing machine-wide execution policy:

```powershell
.\.venv\Scripts\python.exe -m pip --version
```

### Windows (Command Prompt)

From an existing project directory:

```bat
py -3.13 -m venv .venv
.venv\Scripts\activate.bat
```

### What happens during activation?

Activation adjusts the current shell's PATH so python and pip resolve to the environment's executable paths. The prompt usually shows `(.venv)`. Activation does not start a separate operating system and is not mandatory.

Verify the active environment:

```bash
python --version
python -m pip --version
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
```

The final result should be True when using a venv interpreter.

On Linux and macOS, `.venv/bin/python` can be invoked directly without activation. On Windows, use `.venv\Scripts\python.exe`.

### Select the environment in VS Code

1. Open the project folder.
2. Install Microsoft's Python extension.
3. Open the Command Palette.
4. Choose Python: Select Interpreter.
5. Select the interpreter inside the project's .venv folder.

### Deactivate the environment

```bash
deactivate
```

This returns the shell to its previous interpreter path. It does not uninstall dependencies or delete the environment.

## 13. Package management inside a virtual environment

After activation:

```bash
python -m pip install --upgrade pip
python -m pip install requests boto3
python -m pip list
python -m pip show requests
python -m pip check
```

The examples install packages for local exploration. In production, install approved, tested versions rather than automatically upgrading dependencies.

### Requirements file

From a clean project environment containing only its intended dependencies:

```bash
python -m pip freeze > requirements.txt
```

Restore dependencies on another machine after creating and activating an appropriate environment:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

A freeze file records installed versions, including transitive dependencies. It can support reproducible installs but is not, by itself, a cross-platform lockfile or complete guarantee of reproducibility. For production applications, use a reviewed lock or constraints workflow, compatible interpreter versions, tested deployment platforms and package hashes where appropriate.

Other commonly used commands:

| Command (inside venv) | Purpose |
| --- | --- |
| `python -m pip list` | List installed packages |
| `python -m pip show boto3` | Inspect package metadata |
| `python -m pip install -r requirements.txt` | Install recorded dependencies |
| `python -m pip uninstall requests` | Remove a package (may affect dependent tools) |
| `python -m pip check` | Check installed dependency consistency |

### Demonstrate isolation using two projects

On Linux/macOS (use the selected interpreter version):

```bash
mkdir -p project-a project-b
python3 -m venv project-a/.venv
python3 -m venv project-b/.venv

project-a/.venv/bin/python -m pip install requests
project-a/.venv/bin/python -m pip show requests
project-b/.venv/bin/python -m pip list
```

The package installed in project A is not automatically installed in project B. On Windows, use each project's `.venv\Scripts\python.exe` equivalent.

## 14. Recommended repository structure

For this lesson:

```text
day-04-functions-modules-packages/
├── README.md
├── calculator/
│   ├── calculator.py
│   └── interactive_calculator.py
├── modules/
│   ├── resource_utils.py
│   └── main.py
└── packages/
    ├── main.py
    └── devops_tools/
        ├── __init__.py
        └── resources.py
```

Create source files from the examples above. A typical maintained project later adds tests, a dependency declaration and a .gitignore.

Example .gitignore:

```gitignore
.venv/
venv/
__pycache__/
*.py[cod]
.env
.pytest_cache/
build/
dist/
```

Commit source code, configuration templates (without secrets) and reviewed dependency definitions. Recreate virtual environments on target systems instead of committing or copying them between operating systems.

## 15. Developer and DevOps best practices

- Use snake_case for function and module names and descriptive action verbs.
- Use four spaces for indentation.
- Give each function a focused responsibility.
- Prefer explicit parameters and returned values over global mutable state.
- Use docstrings and type hints for reusable functions.
- Validate inputs and handle specific exceptions; do not silently suppress errors.
- Keep calculation logic independent of printing and cloud API calls where possible.
- Use explicit imports and guard script entry points.
- Verify dependency names and maintain tested, reviewed dependency versions.
- Use one virtual environment per independent project.
- Never commit AWS access keys, tokens, passwords or environment directories.
- In AWS automation, use approved IAM roles/profiles, least privilege, idempotency and dry runs or mock clients when feasible.
- Test functions before integrating them into a CI/CD pipeline.

## 16. Hands-on exercises

1. Create four calculator functions that accept two numbers and return results.
2. Handle division by zero without crashing unexpectedly.
3. Add a reusable percent utilization function.
4. Move that function into a module and import it from main.py.
5. Create a devops_tools package with separate compute and storage modules.
6. Create two virtual environments; install a package in only one and verify isolation.
7. Generate requirements.txt from a clean environment and recreate that environment.
8. Write functions that return S3 and EC2 creation plans without making real API calls.

## 17. Interview questions

1. What is a function? Why is it useful in DevOps?
2. What is the difference between parameters and arguments?
3. What is the difference between print and return?
4. What does a function return without a return statement?
5. What are positional, keyword and default arguments?
6. What are *args and **kwargs?
7. Why should mutable default arguments be avoided?
8. What is the difference between a module, package and library?
9. What is the purpose of __init__.py?
10. What does if __name__ == "__main__" do?
11. What is the difference between pip and PyPI?
12. What is a virtual environment, and why do DevOps engineers use one?
13. What is the difference between venv and virtualenv?
14. What happens when you activate a virtual environment?
15. Can you use a virtual environment without activating it?
16. What is requirements.txt, and what are its limitations?
17. How would you manage two projects requiring conflicting dependency versions?

## Official references

- [Python functions and arguments](https://docs.python.org/3.13/tutorial/controlflow.html#defining-functions)
- [Python modules and packages](https://docs.python.org/3.13/tutorial/modules.html)
- [PEP 8 — Style guide](https://peps.python.org/pep-0008/)
- [Python venv](https://docs.python.org/3.13/library/venv.html)
- [pip installation](https://pip.pypa.io/en/stable/installation/)
- [PyPA installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)
- [PyPA packaging projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [Ubuntu Python setup](https://documentation.ubuntu.com/ubuntu-for-developers/howto/python-setup/)
- [RHEL 9 Python instructions](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/installing_and_using_dynamic_programming_languages/assembly_installing-and-using-python_installing-and-using-dynamic-programming-languages)
- [Homebrew Python 3.13](https://formulae.brew.sh/formula/python@3.13)
- [Boto3 S3 create_bucket](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/s3/client/create_bucket.html)
- [Boto3 EC2 run_instances](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/ec2/client/run_instances.html)

---

**Key takeaway:** Use functions to organize logic, modules to organize code, packages to organize related modules, pip to manage dependencies, and virtual environments to isolate project dependencies.
