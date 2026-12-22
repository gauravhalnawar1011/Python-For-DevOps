# Day 01 — Introduction to Python for DevOps & MLOps

> **Level:** Beginner | **Duration:** 2–3 hours | **Prerequisites:** Basic Linux commands

## Learning Objectives

- Understand why DevOps engineers learn Python alongside Bash and PowerShell.
- Choose the appropriate automation tool for a task.
- Understand Python execution, typing and basic syntax.
- Install Python on Windows, Ubuntu, RHEL and macOS.
- Write and execute a first Python script.

## 1. Why Do DevOps Engineers Need Python?

DevOps engineers work with servers, cloud infrastructure, applications and deployment pipelines every day. Common responsibilities include monitoring disk usage, managing directories, analyzing logs, restarting services and communicating with cloud APIs.

Linux servers commonly use a command-line interface (CLI), while Windows servers may use a graphical user interface (GUI) or CLI. Both operating systems support command-line automation.

### Shell commands vs shell scripting

A shell command instructs the shell to perform a specific task. Consider these everyday Linux administration commands:

```bash
df -h
free -h
mkdir -p demo/logs
ls -l demo
rmdir demo/logs
```

Shell scripting brings multiple commands together in a reusable file so that repetitive tasks can be executed automatically. Bash scripts commonly use the `.sh` extension, although the extension is not required.

Create `health-check.sh`:

```bash
#!/usr/bin/env bash
set -e

echo "Disk utilization:"
df -h
echo "Memory utilization:"
free -h
mkdir -p reports
```

Execute it:

```bash
bash health-check.sh
```

Bash is excellent for routine Linux administration and combining existing CLI utilities. PowerShell is particularly useful for Windows administration, Azure and object-based automation. PowerShell 7 also runs on Linux and macOS; Bash runs on Unix-like systems and can run on Windows through WSL or similar environments.

### Why learn another language?

Consider a real-world scenario involving 100 servers across AWS and Azure. You need to retrieve their inventory, filter unhealthy servers, generate CSV reports, call a ticketing API and handle failures. Bash and PowerShell can perform these tasks, but Python often makes complex workflows easier to organize, test and maintain.

Python is particularly useful because it offers:

- Cross-platform execution for portable code.
- Built-in data structures such as lists and dictionaries.
- Libraries for HTTP APIs, cloud SDKs, databases and structured data.
- Reusable functions, modules and packages.
- Exception handling, logging and automated testing.
- A mature ecosystem for data engineering, machine learning and MLOps.

Cross-platform does not mean every script works unchanged: OS-specific commands, permissions and paths still need attention.

## 2. Bash vs PowerShell vs Python vs Ansible

| Tool | Best suited for | Example |
| --- | --- | --- |
| Bash | Linux CLI automation and command pipelines | Rotate logs or check disk usage |
| PowerShell | Windows administration and object-based automation | Manage Windows services or Azure resources |
| Python | Complex logic, APIs, data processing and custom automation | Generate a multi-cloud inventory report |
| Ansible | Declarative configuration management and orchestration | Install and configure NGINX on multiple servers |

### If Ansible exists, why Python?

Ansible is largely implemented in Python, but it is an automation framework rather than a general-purpose programming language. Ansible playbooks normally use YAML and describe desired infrastructure state. Python lets engineers build custom integrations, modules, inventory plugins and applications when existing tools do not meet their requirements.

Use Ansible for repeatable configuration management; use Python for custom application logic and integrations. They can work together.

## 3. Practical comparison: GitHub REST API

Scenario: Retrieve the names of public repositories belonging to the GitHub organization `python`.

### Bash using curl and jq

```bash
curl --fail --silent --show-error 'https://api.github.com/orgs/python/repos?per_page=5' | jq -r '.[].name'
```

- `curl` sends the HTTP request.
- `jq` parses the JSON response and extracts repository names.
- `jq` must be installed separately if unavailable.

### Python using the standard library

Create `github_repos.py`:

```python
import json
from urllib.request import Request, urlopen

url = "https://api.github.com/orgs/python/repos?per_page=5"
request = Request(url, headers={"User-Agent": "devops-learning"})

with urlopen(request, timeout=10) as response:
    repositories = json.load(response)

for repository in repositories:
    print(repository["name"])
```

Run with `python3 github_repos.py` on Linux/macOS or `python github_repos.py` on Windows.

JSON deserialization converts JSON data into Python objects. Here, the response becomes a list of dictionaries. Each dictionary contains repository attributes, and the loop extracts the `name` attribute.

Both examples retrieve up to five repositories, not the entire inventory. Internet access is required; GitHub rate limits may apply. Production scripts should handle HTTP errors, pagination and retries. The Python example uses only built-in modules; the `requests` package is another popular option covered later.

For a short extraction, Bash may be simpler. For filtering, aggregation, reporting, testing and multiple API integrations, Python often becomes easier to maintain.

## 4. Where Python is used in DevOps and MLOps

| Use case | Libraries / tools |
| --- | --- |
| File and directory automation | `pathlib`, `os`, `shutil` |
| Linux command execution | `subprocess` |
| AWS automation | `boto3` |
| Azure automation | Azure SDK for Python |
| REST API integration | `requests`, `urllib` |
| JSON, YAML and CSV | `json`, `PyYAML`, `csv` |
| Kubernetes automation | Kubernetes Python client |
| Logging and testing | `logging`, `pytest` |
| Data processing | `pandas`, `numpy` |
| Model training | `scikit-learn` |
| Model serving | `FastAPI` |
| Experiment tracking | `MLflow` |

## 5. What is Python?

Python is a high-level programming language designed for general-purpose development. Guido van Rossum created it, and its first public release appeared in 1991. It is open source, dynamically typed and supports procedural, object-oriented and functional programming styles.

### Compiled vs interpreted languages

| Compiled approach | Interpreted approach |
| --- | --- |
| Code is translated before execution, often into native machine code. | Code is executed through a runtime or interpreter. |
| C and Go commonly use ahead-of-time compilation. | Python commonly uses an interpreter-based runtime. |

These categories describe implementations, not rigid language boundaries. CPython normally compiles source code into bytecode and executes that bytecode using its virtual machine.

```text
Python source (.py) --> CPython bytecode --> Python virtual machine --> Output
```

### Static vs dynamic typing

In a statically typed language such as Java, variable types are checked before execution:

```java
int port = 8080;
```

In Python, names can refer to objects of different types at runtime:

```python
port = 8080
port = "8080"
```

Python is dynamically typed but strongly typed: it does not automatically combine incompatible types in many operations. For example, `"Port: " + 8080` raises `TypeError`. Use `str(8080)` or an f-string instead.

Optional type hints improve readability and enable static analysis but are not enforced automatically at runtime.


## 6. Installing Python

For the exercises in this course, use Python 3.12 or 3.13, depending on your operating system and dependency compatibility.

> **Important:** Never remove or replace the system Python installation merely to install a newer version for development.

### Windows — WinGet (PowerShell)

#### Step 1: Check WinGet availability

Open PowerShell and run:

```powershell
winget --version
```


#### Step 2: Search for Python 3.13

```powershell
winget search Python.Python
```


#### Step 3: Install Python 3.13

```powershell
winget install --id Python.Python.3.13 --exact
```


Wait until the installation completes successfully.

#### Step 4: Locate the Python installation

The default per-user installation directory is generally:

```text
%LOCALAPPDATA%\Programs\Python\Python313
```


Verify that the Python executable exists:

```powershell
$pythonPath = "$env:LOCALAPPDATA\Programs\Python\Python313"

Test-Path "$pythonPath\python.exe"
```


Expected output:

```text
True
```


#### Step 5: Configure the user PATH

Add Python and its Scripts directory to the user PATH:

```powershell
$pythonPath = "$env:LOCALAPPDATA\Programs\Python\Python313"
$scriptsPath = "$pythonPath\Scripts"

$userPath = [Environment]::GetEnvironmentVariable("Path", "User")

$pathsToAdd = @($pythonPath, $scriptsPath)

foreach ($path in $pathsToAdd) {
    if (($userPath -split ';') -notcontains $path) {
        $userPath = "$userPath;$path"
    }
}

[Environment]::SetEnvironmentVariable("Path", $userPath, "User")
```


Important: Close all existing PowerShell and terminal windows and open a new PowerShell session. Environment variable changes do not automatically update already-running terminal sessions.

#### Step 6: Verify Python installation

```powershell
python --version
python -m pip --version
where.exe python
```


Expected output should identify Python 3.13 and its installation directory:

```text
Python 3.13.x
pip ... from ...
C:\Users\<username>\AppData\Local\Programs\Python\Python313\python.exe
```


#### Step 7: Troubleshooting if Python is not recognized

If PowerShell displays:

```text
Python was not found; run without arguments to install from the Microsoft Store.
```


First, test Python directly using its full installation path:

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" --version
```


If this works, Python is installed correctly.

For the current PowerShell session, temporarily update PATH:

```powershell
$pythonPath = "$env:LOCALAPPDATA\Programs\Python\Python313"
$scriptsPath = "$pythonPath\Scripts"

$env:Path = "$pythonPath;$scriptsPath;$env:Path"
```


Try again:

```powershell
python --version
python -m pip --version
```


If Windows continues resolving the Microsoft Store alias, open:

Settings → Apps → Advanced app settings → App execution aliases

Check the python.exe and python3.exe entries and disable the Microsoft Store aliases if they are enabled.

Close and reopen PowerShell, then verify:

```powershell
python --version
python -m pip --version
where.exe python
```


#### Alternative: Use the Python Launcher

If the Python Launcher is installed, you can also check:

```powershell
py -3.13 --version
py -3.13 -m pip --version
```


You can use py -3.13 instead of python in subsequent commands if the launcher works but the python command does not.

Official resources:

- [Official Python downloads](https://www.python.org/downloads/)
- [Microsoft Python setup guide](https://learn.microsoft.com/en-us/windows/python/beginners)
### Ubuntu / Debian — APT

Update package information and install Python, pip and virtual environment support:

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```


Verify the installation:

```bash
python3 --version
python3 -m pip --version
command -v python3
```


Ubuntu 24.04 normally provides Python 3.12 through its standard repositories. Other releases may provide different versions.

Official resource:

- [Ubuntu Python development documentation](https://documentation.ubuntu.com/ubuntu-for-developers/)
### Red Hat Enterprise Linux — DNF

For RHEL 9.4 or later in the RHEL 9 series, with the appropriate repositories enabled:

```bash
sudo dnf install -y python3.12 python3.12-pip
```


Verify the installation:

```bash
python3.12 --version
python3.12 -m pip --version
```


For other RHEL releases, inspect available packages:

```bash
sudo dnf search python3
```


Follow the documentation for your specific RHEL release.

Use python3.12 explicitly in subsequent examples if python3 refers to a different version.

Official resource:

- [RHEL 9 Python documentation](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/)
### macOS — Homebrew

Install Homebrew using the instructions at brew.sh if it is not already installed.

Check Homebrew:

```bash
brew --version
```


Install Python 3.13:

```bash
brew install python@3.13
```


Verify the installation:

```bash
python3.13 --version
python3.13 -m pip --version
```


Use python3.13 explicitly for the exercises if python3 points to a different installation.

Official resources:

- [Homebrew Python formula](https://formulae.brew.sh/formula/python@3.13)
- [Official Python macOS documentation](https://docs.python.org/3/using/mac.html)
### Installation Verification Summary
| Operating system | Python command | Version check |
| --- | --- | --- |
| Windows | python or py -3.13 | python --version |
| Ubuntu / Debian | python3 | python3 --version |
| RHEL | python3.12 | python3.12 --version |
| macOS | python3.13 | python3.13 --version |

Note: Always use the Python executable that you verified successfully on your operating system. The python, python3 and python3.13 commands are not interchangeable on every platform.

## 7. Configure Visual Studio Code

1.  Download and install [VS Code](https://code.visualstudio.com/).
2.  Open Extensions and install **Python** by Microsoft (`ms-python.python`).
3.  Open your project folder.
4.  Open the Command Palette and select **Python: Select Interpreter**.
5.  Select the Python version installed for this course.

## 8. Write your first Python program

### Interactive mode (REPL)

Run `python3` on Linux/macOS or `python` on Windows.

```python
>>> print("Hello, DevOps!")
Hello, DevOps!
>>> 10 + 20
30
>>> exit()
```

The `>>>` symbols are interpreter prompts; do not type them into a script.

### Script mode

Create a file named `hello.py`:

```python
# My first Python program
print("Hello, DevOps!")
print("Welcome to Python for DevOps and MLOps")
```

Execute it:

```bash
python3 hello.py
```

On Windows, use `python hello.py`.

### Comments and indentation

In Python, a single-line comment begins with `#`. Unlike languages that use braces to group statements, Python uses indentation to define code blocks. Use four spaces per indentation level.

```python
# Check whether a server is healthy
if True:
    print("Server is healthy")
```

## 9. Introduction to virtual environments

A virtual environment creates an isolated space for each project’s Python packages, preventing dependency conflicts with other projects and system Python. We will cover dependency management in detail in a later lesson.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use `.\.venv\Scripts\python.exe` directly without changing execution policy.

After activation, run `python --version`. Use `deactivate` to exit. Avoid installing project packages with `sudo pip`.

## 10. Hands-on exercises

- [ ] Install Python and verify its version.
- [ ] Configure VS Code and select the interpreter.
- [ ] Run five individual Linux shell commands.
- [ ] Create and execute `health-check.sh` on a Linux machine.
- [ ] Create `hello.py` and print your name, role and learning goal.
- [ ] Execute the GitHub API examples and compare their output.
- [ ] Create and activate a virtual environment.

## 11. Interview questions

1.  Why is Python useful for DevOps engineers?
2.  What is the difference between a shell command and a shell script?
3.  When would you choose Bash instead of Python?
4.  Can Python replace Ansible? Explain.
5.  What is dynamic typing?
6.  Is Python compiled or interpreted?
7.  What is the difference between interactive mode and script mode?
8.  Why should we use virtual environments?

## References

- [Official Python tutorial](https://docs.python.org/3/tutorial/)
- [Python installation and usage](https://docs.python.org/3/using/)
- [PEP 8 --- Python style guide](https://peps.python.org/pep-0008/)
- [GitHub REST API --- Repositories](https://docs.github.com/en/rest/repos/repos)
- [Ansible documentation](https://docs.ansible.com/)
- [PowerShell documentation](https://learn.microsoft.com/en-us/powershell/)

---

**Key takeaway:** Python complements existing automation tools rather than replacing them. Choose Bash for straightforward shell tasks, PowerShell for object-based administration, Ansible for configuration management and Python for complex workflows that require reusable logic, APIs or data processing.

**Next:** Day 02 --- Variables, Keywords and Naming Conventions.
