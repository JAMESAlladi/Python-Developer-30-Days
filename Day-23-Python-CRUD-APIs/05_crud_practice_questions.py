# Day 23 - CRUD Practice Questions

employees = []

# Q1. Create an employee
def create_employee(emp_id, name, department):
    employee = {
        "id": emp_id,
        "name": name,
        "department": department
    }
    employees.append(employee)
    print("Employee added successfully!")


# Q2. Display all employees
def display_employees():
    print("\nEmployee Records:")

    if not employees:
        print("No employees found!")
        return

    for employee in employees:
        print(employee)


# Q3. Search employee by ID
def search_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            print("Employee found:", employee)
            return

    print("Employee not found!")


# Q4. Update employee department
def update_department(emp_id, new_department):
    for employee in employees:
        if employee["id"] == emp_id:
            employee["department"] = new_department
            print("Department updated successfully!")
            return

    print("Employee not found!")


# Q5. Delete employee
def delete_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            print("Employee deleted successfully!")
            return

    print("Employee not found!")


# Testing all operations
create_employee(1, "James", "IT")
create_employee(2, "John", "HR")

display_employees()
search_employee(1)
update_department(1, "Software Development")
display_employees()
delete_employee(2)
display_employees()
