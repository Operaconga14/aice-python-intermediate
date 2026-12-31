# TASK 1: Use zip() with a dictionary comprehension

names = ["Joseph", "David", "Peter", "John", "James"]

scores = [85, 70, 90, 65, 75]

# Create a dictionary mapping each name to its score
student_scores = {
    name: score
    for name, score in zip(names, scores)
}

print("Student Scores:")
print(student_scores)


# TASK 2: Use a set comprehension to extract unique first letters

names = ["Anna", "Alex", "Peter", "Andrew", "Paul", "Alice", "David", "Daniel"]

# Extract unique first letters
unique_letters = {
    name[0]
    for name in names
}

print("\nUnique First Letters:")
print(unique_letters)