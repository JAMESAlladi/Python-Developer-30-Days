# Day 23 - Python CRUD Basics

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


# READ operation
def read_students():
    print("\nStudent Records:")

    for student in students:
        print(student)


# UPDATE operation
def update_student(student_id, new_name):
    for student in students:
        if student["id"] == student_id:
            student["name"] = new_name
            print("Student updated successfully!")
            return

    print("Student not found!")


# DELETE operation
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Testing CRUD operations
create_student(1, "James", "Python")
create_student(2, "John", "Data Science")

read_students()

update_student(1, "James Alladi")
read_students()

delete_student(2)
read_students()
