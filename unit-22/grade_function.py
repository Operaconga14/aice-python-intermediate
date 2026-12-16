def get_score(score):
    grade = get_grade(score)
    return grade

def get_grade(score):
    if (score >= 50):
        return f"Grade: {score} D - You passed"
    if (score >= 70):
        return f"Grade: {score} C - Third Grade"
    if (score >= 80):
        return f"Grade: {score} B - Second Grade"
    if (score > 90):
        return f"Grade: {score} A - First Grade"
    else: 
        return f"Grade: {score} You failed"




result = get_score(70)

print(result)
