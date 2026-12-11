# Day 23 - Create and Read Operations

students = []

# CREATE operation
def create_student(student_id, name, course):
    student = {
        "id": student_id,
        "name": name,
        "course": course
    }

    students.append(student)
    print("Student created successfully!")


# READ all students
def read_students():
    print("\nAll Student Records:")

    for student in students:
        print(student)


# READ a specific student
def read_student(student_id):
    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found:", student)
            return

    print("Student not found!")


# Testing CREATE operation
create_student(1, "James", "Python")
create_student(2, "John", "Data Science")
create_student(3, "David", "Full Stack Development")

# Testing READ operations
read_students()
read_student(2)
read_student(5)
