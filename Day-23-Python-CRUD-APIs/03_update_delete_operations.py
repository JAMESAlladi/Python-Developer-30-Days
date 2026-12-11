# Day 23 - Update and Delete Operations

students = [
    {"id": 1, "name": "James", "course": "Python"},
    {"id": 2, "name": "John", "course": "Data Science"},
    {"id": 3, "name": "David", "course": "Full Stack"}
]

# UPDATE operation
def update_student(student_id, new_name, new_course):
    for student in students:
        if student["id"] == student_id:
            student["name"] = new_name
            student["course"] = new_course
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


# Display student records
def display_students():
    print("\nStudent Records:")
    for student in students:
        print(student)


# Testing UPDATE
display_students()

update_student(1, "James Alladi", "Python Developer")
display_students()

# Testing DELETE
delete_student(2)
display_students()

# Test deleting a missing student
delete_student(10)
