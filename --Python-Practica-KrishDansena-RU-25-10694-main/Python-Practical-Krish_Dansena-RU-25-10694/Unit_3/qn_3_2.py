

# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 3
# Question: Q3.2
# Program: University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full Time")
        print("Monthly Salary:", self.calculate_salary())


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

    def display_info(self):
        super().display_info()
        print("Employee Type: Part Time")
        print("Monthly Salary:", self.calculate_salary())


# Intern Employee
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * (self.attendance / 100)

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")
        print("Monthly Salary:", self.calculate_salary())


employees = []

while True:
    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        salary = float(input("Base Salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))

        employees.append(
            FullTimeEmployee(emp_id, name, dept, salary, hra, da, bonus)
        )
        print("Full Time Employee Added!")

    elif choice == "2":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        rate = float(input("Hourly Rate: "))
        hours = float(input("Hours Worked: "))

        employees.append(
            PartTimeEmployee(emp_id, name, dept, rate, hours)
        )
        print("Part Time Employee Added!")

    elif choice == "3":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        stipend = float(input("Fixed Stipend: "))
        attendance = float(input("Attendance Percentage: "))

        employees.append(
            Intern(emp_id, name, dept, stipend, attendance)
        )
        print("Intern Added!")

    elif choice == "4":
        print("\n===== MONTHLY PAYROLL REPORT =====")

        total_expenditure = 0

        if not employees:
            print("No employees found.")

        for emp in employees:
            emp.display_info()
            total_expenditure += emp.calculate_salary()
            print("-" * 35)

        print("Total Employees:", len(employees))
        print("Total Monthly Expenditure:", total_expenditure)

    elif choice == "5":
        print("Payroll System Closed!")
        break

    else:
        print("Invalid Choice! Try Again.")
