
# Day 22 - Python Inheritance

# Parent class
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Salary:", self.salary)


# Child class
class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_role(self):
        print("Role: Software Developer")
        print("Programming Language:", self.programming_language)


# Creating an object
developer = Developer("James", 50000, "Python")

# Calling inherited method
developer.display_details()

# Calling child class method
developer.display_role()
