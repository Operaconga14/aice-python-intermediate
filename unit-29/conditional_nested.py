scores = [85, 45, 70, 30, 90, 50, 25]
results = ["Pass" if score >= 50 else "Fail" for score in scores]

numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [number for sublist in numbers for number in sublist]

print(results)
print(flattened)