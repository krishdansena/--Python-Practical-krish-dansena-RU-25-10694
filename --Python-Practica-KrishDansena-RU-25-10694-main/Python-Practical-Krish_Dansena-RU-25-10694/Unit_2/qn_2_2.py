
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 2
# Question: Q2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + recursive_sum(arr[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


# Default and keyword arguments
def student_info(name, course="Python"):
    global operations
    operations += 1
    print("Name:", name)
    print("Course:", course)


# Local and global scope
def show_operations():
    global operations
    operations += 1
    print("Total Operations:", operations)


# Lambda, filter and map pipeline
def data_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: x * 0.90, squared))

    print("Original List:", numbers)
    print("Cleaned List:", clean)
    print("Even Numbers:", evens)
    print("Squared Values:", squared)
    print("Discounted Values:", discounted)


while True:
    print("\n====== FUNCTIONAL DATA TOOLKIT ======")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Student Information")
    print("6. Data Transformation Pipeline")
    print("7. Show Total Operations")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter number of terms: "))
        if n < 0:
            print("Enter a non-negative number!")
            continue

        print("Fibonacci:", end=" ")
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()
        operations += 1

    elif choice == "2":
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        operations += 1

    elif choice == "3":
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", recursive_sum(arr))
        operations += 1

    elif choice == "4":
        arr = sorted(list(map(int, input("Enter numbers: ").split())))
        target = int(input("Enter target: "))

        result = binary_search(arr, target, 0, len(arr) - 1)
        print("Sorted List:", arr)
        print("Index:", result)
        operations += 1

    elif choice == "5":
        name = input("Enter student name: ")
        course = input("Enter course (press Enter for default): ")

        if course:
            student_info(name, course=course)
        else:
            student_info(name)

    elif choice == "6":
        numbers = list(map(int, input("Enter numbers: ").split()))
        data_pipeline(numbers)
        operations += 1

    elif choice == "7":
        show_operations()

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
