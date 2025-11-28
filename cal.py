# Simple Python Calculator

def calculator():
    print("Simple Python Calculator")
    print("========================")

    while True:
        try:
            num1 = float(input("\nEnter first number (or 'q' to quit): "))
        except ValueError:
            print("Exiting calculator. Goodbye!")
            break

        operator = input("Enter an operator (+, -, *, /): ")

        try:
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input for second number. Try again.")
            continue

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("Cannot divide by zero!")
                continue
            result = num1 / num2
        else:
            print("Invalid operator! Use +, -, *, or /.")
            continue

        print(f"Result: {num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    calculator()
