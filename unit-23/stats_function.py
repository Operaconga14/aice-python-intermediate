numbers = [5, 10, 20, 2, 8]

def analyse(numbers):
    max = numbers[0]
    min = numbers[0]
    total = sum(numbers)
    lenght = len(numbers)
    average = total / lenght

    for num in numbers:
        if num < min:
            min = num

        if num > max:
            max = num
            

    return max, min, average

print(analyse(numbers))
