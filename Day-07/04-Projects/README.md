# Day 07 — DevOps Practical Projects

## Project 1: EC2 instance-type policy CLI

### Requirement

Accept a requested EC2 instance type via sys.argv[1]. If the requested type is t2.micro, print that the training policy permits it. Otherwise reject it. Check the argument count before indexing sys.argv, normalize input and report a nonzero exit status for rejected/missing input.

**Important:** t2.micro is the illustrative course allowlist, not a guarantee of Free Tier eligibility. AWS account creation date, program/plan, credits, region, AMI, usage and associated resources can affect costs and availability. Check current account-specific eligibility and pricing using the [EC2 Free Tier documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html) and billing tools. No instance is created by this program.

### Run

From Day-07:

```bash
python3 04-Projects/ec2_instance_check.py t2.micro
python3 04-Projects/ec2_instance_check.py m5.large
python3 04-Projects/ec2_instance_check.py
```

Expected:
- t2.micro: PLAN ONLY message; exit 0.
- m5.large: Rejected message to stderr; exit 1.
- No argument: Usage message to stderr; exit 2.

### Source

[ec2_instance_check.py](ec2_instance_check.py)

## Project 2: Infrastructure event router

Pattern-match mock dictionaries from an API/webhook, then use if statements for business rules such as allowed environments and nonblank service names. It illustrates why match and if can complement each other in a single program.

```bash
python3 04-Projects/event_router.py
```

Expected output:

```text
PLAN: deploy api to dev
Reject: unsupported environment
PLAN: check status of api
Reject: unsupported event
```

### Source

[event_router.py](event_router.py)

## Automated tests

```bash
python3 -m unittest discover -s 04-Projects -p "test_*.py" -v
```

The tests check both pure policy and CLI behavior, including missing/invalid arguments, and valid/malformed events.

## Student extensions

- Make the allowlist configurable.
- Add region validation and a separate "plan only" message.
- Route another action and handle unknown or malformed payloads.
- Use authentication, authorization, idempotency, and tested deployment policies before integrating a real webhook or cloud API. The demos do not authorize actual cloud operations.

[Test source](test_projects.py)
