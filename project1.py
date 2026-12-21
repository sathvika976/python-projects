
def calculator():
    print("\n--- Basic Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Error: Division by zero!")
            else:
                print("Result:", a / b)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers.")


def currency_converter():
    print("\n--- Currency Converter ---")
    print("1. INR to USD")
    print("2. USD to INR")
    print("3. INR to EUR")
    print("4. EUR to INR")

    choice = input("Enter your choice: ")

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative.")
            return

        if choice == "1":
            rate = float(input("Enter current INR to USD rate: "))
            result = amount * rate

        elif choice == "2":
            rate = float(input("Enter current USD to INR rate: "))
            result = amount * rate

        elif choice == "3":
            rate = float(input("Enter current INR to EUR rate: "))
            result = amount * rate

        elif choice == "4":
            rate = float(input("Enter current EUR to INR rate: "))
            result = amount * rate

        else:
            print("Invalid choice!")
            return

        if rate <= 0:
            print("Exchange rate must be positive.")
        else:
            print("Converted Amount:", round(result, 2))

    except ValueError:
        print("Please enter valid values.")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Meters")
    print("2. Meters to Kilometers")
    print("3. Kilograms to Grams")
    print("4. Grams to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")

    choice = input("Enter your choice: ")

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            result = value * 1000
        elif choice == "2":
            result = value / 1000
        elif choice == "3":
            result = value * 1000
        elif choice == "4":
            result = value / 1000
        elif choice == "5":
            result = (value * 9/5) + 32
        elif choice == "6":
            result = (value - 32) * 5/9
        else:
            print("Invalid choice!")
            return

        print("Converted Value:", round(result, 2))

    except ValueError:
        print("Please enter a valid number.")


# Main Program
while True:
    print("\n================================")
    print(" INTERACTIVE CALCULATOR")
    print("================================")
    print("1. Calculator")
    print("2. Currency Converter")
    print("3. Unit Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()

    elif choice == "2":
        currency_converter()

    elif choice == "3":
        unit_converter()

    elif choice == "4":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
