# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Asha", "IT", 30000, hra=9000, da=4000, bonus=2500),
    PartTimeEmployee("E102", "Ravi", "Support", 0, hourly_rate=400, hours_worked=60),
    Intern("E103", "Mina", "Data", 0, stipend=12000, attendance_factor=0.9),
]
print("MONTHLY PAYROLL REPORT")
total = 0
for employee in employees:
    salary = employee.calculate_salary()
    total += salary
    print(employee.display_info(), "| Salary: Rs.", f"{salary:,.2f}")
print("Total expenditure: Rs.", f"{total:,.2f}")
