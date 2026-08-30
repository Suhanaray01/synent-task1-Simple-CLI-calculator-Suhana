def get_number(answer):
    while True:
        value = input(answer).strip()
        try:
            return float(value)
        except ValueError:
            print("Invalid input. Please enter a valid number ")


def get_operation():
    valid_ops = {"1", "2", "3", "4", "+", "-", "*", "/"}
    while True:
        print("\nSelect operation:")
        print("1. Add       (+)")
        print("2. Subtract  (-)")
        print("3. Multiply  (*)")
        print("4. Divide    (/)")
        choice = input("Enter choice (1/2/3/4 or +/-/*//): ").strip()
        if choice in valid_ops:
            return choice
        print("Invalid choice. Please select a valid operation.")


def calculate(a, b, op):
    if op in ("1", "+"):
        return a + b, "+"
    elif op in ("2", "-"):
        return a - b, "-"
    elif op in ("3", "*"):
        return a * b, "*"
    elif op in ("4", "/"):
        if b == 0:
            return None, "/"
        return a / b, "/"


def format_result(value):
    if value == int(value):
        return str(int(value))
    return str(value)


def main():
    print("=" * 50)
    print("        SIMPLE CLI CALCULATOR")
    print("=" * 50)

    while True:
        num1 = get_number("\nEnter first number: ")
        op = get_operation()
        num2 = get_number("Enter second number: ")

        result, symbol = calculate(num1, num2, op)

        if result is None:
            print("\nError: Division by zero is invalid.Please try again !")
        else:
            print(f"\nResult: {format_result(num1)} {symbol} {format_result(num2)} = {format_result(result)}")

        again = input("\n Do you want to perform another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for using the CLI calculator. bye!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCalculator interrupted. bye!")
