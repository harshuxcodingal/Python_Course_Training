# M4 - Activity & ACP Submission
# Mini project using lists, tuples, dictionaries, sets and functions.

students = []


def add_student(name, age, marks):
    student = {
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)


def show_students():
    print("\n----- STUDENTS -----")

    for student in students:
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])
        print()


def find_topper():
    if not students:
        print("No students available.")
        return

    topper = students[0]

    for student in students:
        if student["marks"] > topper["marks"]:
            topper = student

    print("Topper:", topper["name"])
    print("Marks:", topper["marks"])


# Add students
add_student("Aarav", 15, 92)
add_student("Riya", 16, 88)
add_student("Rahul", 15, 95)

show_students()
find_topper()


# Tuple example
school_info = ("Coding School", "Pune", 2026)
print("School:", school_info[0])
print("City:", school_info[1])


# Set example
subjects = {"Python", "SQL", "Python", "DSA"}
print("Subjects:", subjects)
