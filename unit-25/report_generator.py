import datetime
import random
import my_utils

grades = [50, 70, 90, 80, 60]

def calculate_grades():
    grade = random.randint(50, 100)
    score = random.shuffle(grades)
    time = datetime.datetime.now()

    average = sum(grades) / len(grades)

    print(f"Grade: {grade}, Score: {score}, Time: {time}, Average: {average}")


if __name__ == "__main__":
    calculate_grades()