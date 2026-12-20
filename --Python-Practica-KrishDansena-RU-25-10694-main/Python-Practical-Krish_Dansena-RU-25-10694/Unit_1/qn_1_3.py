
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 1
# Question: Q1.3
# Program: Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

# Accept student details
for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        mark = float(input(f"Enter marks of Subject {j+1}: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            mark = float(input(f"Enter marks of Subject {j+1} again: "))

        marks.append(mark)

    # Store data as nested tuple
    student = (roll_no, name, tuple(marks))
    students.append(student)

# Convert list into tuple
students = tuple(students)

# Grade calculation
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

print("\n========== STUDENT GRADEBOOK ==========")

results = []

subject_totals = [0, 0, 0, 0]
passed_students = 0

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4
    grade = calculate_grade(percentage)

    if all(mark >= 40 for mark in marks):
        passed_students += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, total, percentage, grade))

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total, "/ 400")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

# Class topper and lowest scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n========== CLASS ANALYTICS ==========")

print("Class Topper:", topper[0])
print("Topper Percentage:", round(topper[2], 2), "%")

print("\nLowest Scorer:", lowest[0])
print("Lowest Percentage:", round(lowest[2], 2), "%")

# Subject-wise averages
print("\nSubject-wise Averages:")

for i in range(4):
    average = subject_totals[i] / n
    print(f"Subject {i+1}: {average:.2f}")

print("\nStudents Passed in All Subjects:", passed_students)

# Rank students by percentage
ranked_students = tuple(
    sorted(results, key=lambda x: x[2], reverse=True)
)

print("\n========== RANKING ==========")

for rank, student in enumerate(ranked_students, 1):
    print(
        rank,
        student[0],
        "-",
        round(student[2], 2),
        "%",
        "- Grade:",
        student[3]
    )

print("\n========== END OF REPORT ==========")
