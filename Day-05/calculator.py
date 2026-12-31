import sys


def add(num1, num2):
    return num1 + num2


def sub(num1, num2):
    return num1 - num2


def mul(num1, num2):
    return num1 * num2


def main():
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <num1> <operation> <num2>")
        sys.exit(1)

    num1 = float(sys.argv[1])
    operation = sys.argv[2]
    num2 = float(sys.argv[3])

    if operation == "add":
        output = add(num1, num2)

    elif operation == "sub":
        output = sub(num1, num2)

    elif operation == "mul":
        output = mul(num1, num2)

    else:
        print("Invalid operation. Use add, sub or mul.")
        sys.exit(1)

    print("Result:", output)


if __name__ == "__main__":
    main()
