students = [
        {"name": "Joseph", "score": 80},
        {"name": "Martins", "score": 70},
        {"name": "Joy", "score": 60},
        {"name": "Micheal", "score": 50}
]

def get_grade(students):
    get_remark(students)

def get_remark(grades):

    for student in grades:
        if student["score"] >= 80:
            print(f"name:{student['name']} score: {student['score']} grade: A")
        elif student["score"] >= 70:
            print(f"name: {student['name']} score: {student['score']} grade: B")
        elif student["score"] >= 60:
            print(f"name: {student['name']} score: {student['score']} grade: C")
        else:
            print(f"name: {student['name']} score: {student['score']} grade: D")
    


get_grade(students)
print(get_grade(students))
