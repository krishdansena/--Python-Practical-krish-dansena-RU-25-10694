
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 2
# Question: Q2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculate(choice, a, b=None):
    if choice == 1:
        return a + b

    elif choice == 2:
        return a - b

    elif choice == 3:
        return a * b

    elif choice == 4:
        return a / b

    elif choice == 5:
        return math.pow(a, b)

    elif choice == 6:
        if a < 0:
            raise NegativeSqrtError("Square root of negative number!")
        return math.sqrt(a)

    elif choice == 7:
        if a <= 0:
            raise ValueError("Logarithm requires a positive number!")
        return math.log(a)

    elif choice == 8:
        return math.sin(math.radians(a))

    elif choice == 9:
        return math.cos(math.radians(a))

    elif choice == 10:
        return math.tan(math.radians(a))

    else:
        raise ValueError("Invalid choice!")


while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("12. Exit")

    choice = 0

    try:
        choice = int(input("Enter choice: "))

        if choice == 12:
            print("Calculator Closed!")
            break

        if choice == 11:
            print("\nCalculation History:")
            if history:
                for item in history:
                    print(item)
            else:
                print("No calculations yet.")
            continue

        if choice < 1 or choice > 10:
            raise ValueError("Invalid menu choice!")

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = calculate(choice, a, b)

        else:
            a = float(input("Enter number: "))
            result = calculate(choice, a)

        print("Result:", result)

        history.append((choice, a, result))

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")

    except OverflowError:
        print("Error: Number is too large!")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)

    else:
        print("Calculation completed successfully!")

    finally:
        print("Audit Status: Operation checked.")
