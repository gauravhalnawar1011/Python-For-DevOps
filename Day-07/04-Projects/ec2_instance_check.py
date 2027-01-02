"""Local EC2 instance-type policy check. No AWS API calls."""

import sys

# Illustrative organization policy, NOT AWS Free Tier eligibility.
ALLOWED_INSTANCE_TYPES = {"t2.micro"}


def is_allowed(instance_type):
    return instance_type in ALLOWED_INSTANCE_TYPES


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python ec2_instance_check.py <instance_type>",
            file=sys.stderr,
        )
        return 2

    instance_type = sys.argv[1].strip().lower()

    if is_allowed(instance_type):
        print(f"PLAN ONLY: {instance_type} is allowed by the training policy.")
        return 0
    else:
        print("Rejected: instance type not allowed by the training policy.",
              file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
