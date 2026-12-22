
import csv

# 1. Read employee data from CSV
employees = []

with open("data/employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Employee data loaded:", len(employees))


# 2. Bonus function using *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])

    return total


print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=6000))


# 3. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# 4. Manager inherits Employee
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, Team Size: {self.team_size}"


# 5. Custom exception
class InvalidSalaryError(Exception):
    pass


try:
    emp = Employee("Arun", 30000)
    print("Annual Salary:", emp.annual_salary())

    manager = Manager("Priya", 45000, 5)
    print("Manager Details:", manager.get_details())

    invalid_emp = Employee("Test", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


# 6. List comprehension - salary above 50000
high_salary_names = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", high_salary_names)


# 7. Map and lambda - 10% salary increase
increased_salaries = list(
    map(lambda emp: emp["salary"] * 1.1, employees)
)

print("After 10% raise:", increased_salaries)


# 8. Filter - Chennai employees
chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

print("Chennai:", [emp["name"] for emp in chennai_employees])


# 9. For loop with continue and break
print("Salary processing:")

for emp in employees:
    salary = emp["salary"]

    if salary == 0:
        continue

    print(emp["name"], salary)

    if salary > 85000:
        print("Salary above 85000 found. Stopping.")
        break
