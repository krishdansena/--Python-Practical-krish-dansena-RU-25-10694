

# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 4
# Question: Q4.1
# Program: Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter
import re

# Generate sample server log file
sample_logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:05:00 INFO User logged in",
    "2026-12-19 09:10:00 WARNING High memory usage",
    "2026-12-19 09:15:00 ERROR Database connection failed",
    "2026-12-19 09:20:00 INFO Request processed",
    "2026-12-19 09:25:00 INFO User logged out",
    "2026-12-19 09:30:00 WARNING CPU usage is high",
    "2026-12-19 09:35:00 ERROR File not found",
    "2026-12-19 09:40:00 INFO Backup completed",
    "2026-12-19 09:45:00 INFO Server running",
    "2026-12-19 09:50:00 WARNING Disk space low",
    "2026-12-19 09:55:00 ERROR Network timeout",
    "2026-12-19 10:00:00 INFO User logged in",
    "2026-12-19 10:05:00 INFO Data saved",
    "2026-12-19 10:10:00 WARNING Slow response",
    "2026-12-19 10:15:00 ERROR Authentication failed",
    "2026-12-19 10:20:00 INFO System updated",
    "2026-12-19 10:25:00 INFO Request completed",
    "2026-12-19 10:30:00 ERROR Server error",
    "2026-12-19 10:35:00 INFO Server stopped"
]

# Write sample logs using write mode
with open("server.log", "w") as file:
    for log in sample_logs:
        file.write(log + "\n")

print("Sample server.log file created successfully!")

# Read and analyze log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Count severity levels
severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

# Find top 5 frequent words
words = re.findall(r'\b[a-zA-Z]+\b', content.lower())
common_words = Counter(words).most_common(5)

# Generate formatted report
report = f"""
========== SERVER LOG ANALYSIS REPORT ==========

Total Lines      : {total_lines}
Total Words      : {total_words}
Total Characters : {total_characters}

Severity Summary:
INFO             : {severity['INFO']}
WARNING          : {severity['WARNING']}
ERROR            : {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in common_words:
    report += f"{word:<15}: {count}\n"

report += "\n========== END OF REPORT ==========\n"

# Write report using write mode
with open("report.txt", "w") as file:
    file.write(report)

# Append audit timestamp
with open("audit.txt", "a") as file:
    file.write(
        "Report generated at: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

print(report)
print("report.txt created successfully!")
print("audit.txt updated successfully!")
