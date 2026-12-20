
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 4
# Question: Q4.2
# Program: Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET
import statistics
from collections import defaultdict
from html import escape

# Step 1: Create CSV file
records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 72, "Pass"],
    [3, "Priya", "CSE", 91, "Pass"],
    [4, "Rohit", "ECE", 45, "Fail"],
    [5, "Neha", "IT", 88, "Pass"],
    [6, "Karan", "ECE", 65, "Pass"],
    [7, "Anjali", "CSE", 95, "Pass"],
    [8, "Vikas", "IT", 55, "Fail"],
    [9, "Sneha", "ECE", 78, "Pass"],
    [10, "Arjun", "CSE", 82, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

print("CSV file created successfully!")

# Step 2: Read CSV file
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        students.append(row)

# Step 3: Calculate summary statistics
scores = [s["Score"] for s in students]

print("\n===== SUMMARY STATISTICS =====")
print("Total Records:", len(students))
print("Mean Score:", round(statistics.mean(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise statistics
groups = defaultdict(list)

for student in students:
    groups[student["Branch"]].append(student["Score"])

print("\n===== BRANCH-WISE STATISTICS =====")

for branch, marks in groups.items():
    print(
        branch,
        "Mean:", round(statistics.mean(marks), 2),
        "Min:", min(marks),
        "Max:", max(marks),
        "Count:", len(marks)
    )

# Step 4: Filter records
filtered = [s for s in students if s["Score"] >= 60]

print("\nQualified Students:", len(filtered))

# Step 5: Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

print("JSON file created successfully!")

# Step 6: Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("XML file created successfully!")

# Step 7: Generate HTML report
html = """
<!DOCTYPE html>
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    background: #f2f2f2;
    padding: 20px;
}
h2 {
    text-align: center;
    color: #333;
}
table {
    width: 100%;
    border-collapse: collapse;
    background: white;
}
th, td {
    padding: 12px;
    border: 1px solid #ddd;
    text-align: center;
}
th {
    background: #333;
    color: white;
}
tr:nth-child(even) {
    background: #eee;
}
</style>
</head>
<body>
<h2>Qualified Student Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for s in filtered:
    html += "<tr>"
    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html += f"<td>{escape(str(s[key]))}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("report.html", "w") as file:
    file.write(html)

print("HTML report created successfully!")

print("\nETL Pipeline Completed Successfully!")
