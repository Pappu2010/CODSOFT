# TASK:2 - SIMPLE CALCULATOR


def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Division not possible!!!!"
    return a / b


def main():
    print("***********SIMPLE CALCULATOR***********")

    while True:
        try:
            num1 = float(input("Enter 1st number:"))
            num2 = float(input("Enter 2nd number:"))
            break
        except ValueError:
            print("Please enter valid numbers")

    print("Choose operation to perform:-")
    print("Press 1 or '+' for:ADDITION")
    print("Press 2 or '-' for:SUBTRACTION")
    print("Press 3 or '*' for:MULTIPLICATION")
    print("Press 4 or '/' for:DIVISION")

    choice = input("Enter your choice:")

    if choice == "1" or choice == "+":
        print("Result:", addition(num1, num2))

    elif choice == "2" or choice == "-":
        print("Result:", subtraction(num1, num2))

    elif choice == "3" or choice == "*":
        print("Result:", multiplication(num1, num2))

    elif choice == "4" or choice == "/":
        print("Result:", division(num1, num2))

    else:
        print("!!!!!Invalid input!!!!!")


main()
