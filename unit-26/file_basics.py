students = ["Wunmi", "Esther", "Joseph", "Kate", "Omo"]

with open("student.txt", "w") as file:
    for student in students:
        file.write(student + "\n")

with open("student.txt", "r") as file:
    student = file.readlines()
    number = 0
    for i in student:
        if number < len(student):
            number += 1
            print(f"{number}.{i.strip()}")