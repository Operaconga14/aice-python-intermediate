python_students = {"Amara", "Kofi", "Amara", "Ngozi"}
rust_students = {"Kofi","Fatima", "Amara"}
set(python_students)
set(rust_students)

all_student = python_students | rust_students
both_course = python_students & rust_students
python_only = python_students - rust_students
exclusive = python_students ^ rust_students


print(all_student)
print(both_course)
print(python_only)
print(exclusive)