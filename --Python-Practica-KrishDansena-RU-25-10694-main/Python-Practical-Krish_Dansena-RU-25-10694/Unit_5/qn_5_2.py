
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 5
# Question: Q5.2
# Program: Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create student dataset (20 students)
data = {
    "Name": [
        "Rahul", "Aman", "Priya", "Rohit", "Neha",
        "Karan", "Anjali", "Vikas", "Sneha", "Arjun",
        "Pooja", "Ravi", "Simran", "Deepak", "Nisha",
        "Mohit", "Riya", "Sumit", "Kavya", "Aditya"
    ],

    "Python": [
        85, 70, 95, 45, 88, 65, 92, 55, 78, 82,
        91, 60, 75, 48, 89, 72, 96, 58, 84, 67
    ],

    "Java": [
        80, 75, 92, 50, 85, 68, 94, 60, 82, 78,
        89, 65, 73, 52, 90, 70, 98, 55, 86, 69
    ],

    "Maths": [
        90, 65, 88, 40, 92, 70, 95, 58, 80, 85,
        94, 62, 78, 45, 87, 75, 97, 60, 90, 72
    ],

    "Computer": [
        88, 72, 96, 48, 90, 75, 93, 62, 85, 80,
        92, 68, 79, 50, 91, 77, 99, 64, 88, 74
    ],

    "English": [
        78, 80, 85, 55, 82, 72, 90, 65, 88, 76,
        86, 70, 81, 58, 84, 79, 95, 67, 89, 73
    ]
}

df = pd.DataFrame(data)

# Step 2: Calculate total and percentage
subjects = ["Python", "Java", "Maths", "Computer", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Step 3: Calculate grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Step 4: Display student report
print("\n===== STUDENT PERFORMANCE REPORT =====")
print(df)

print("\n===== SUBJECT AVERAGES =====")
averages = df[subjects].mean()
print(averages)

print("\n===== GRADE DISTRIBUTION =====")
print(df["Grade"].value_counts())

# Step 5: Grouped Bar Chart
x = np.arange(len(subjects))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(
    x - width/2,
    averages.values,
    width,
    label="Average Marks",
    color="skyblue"
)

ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_title("Subject-wise Average Performance")
ax.set_xticks(x)
ax.set_xticklabels(subjects)

for i, value in enumerate(averages.values):
    ax.text(i, value + 1, f"{value:.1f}", ha="center")

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.close()

# Step 6: Pie Chart
grade_counts = df["Grade"].value_counts()

fig, ax = plt.subplots(figsize=(8, 8))

explode = [
    0.1 if grade == grade_counts.idxmax() else 0
    for grade in grade_counts.index
]

ax.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades")

plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.close()

# Step 7: Histogram
fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Student Percentages"
)

ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.set_title("Distribution of Student Percentages")

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.close()

# Step 8: Save student report
df.to_csv("student_report.csv", index=False)

print("\nAll 3 Charts Saved Successfully!")
print("1. bar_chart.png")
print("2. pie_chart.png")
print("3. histogram.png")
print("student_report.csv created successfully!")

print("\n===== END OF REPORT =====")
