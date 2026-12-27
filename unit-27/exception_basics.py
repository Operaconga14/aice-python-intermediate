list_access = [1, 2, 3, 4]

def safe_divide(num1, num2):
    try:
        if num1 <= 0 or num2 <= 0:
            raise ZeroDivisionError("0 cannot dived any number")
        
        return num1 / num2
    except ZeroDivisionError as e:
        raise ZeroDivisionError(e)

def safe_convert(num):
    try:
        if isinstance(num, str):
            raise ValueError("Cannot convert string to string")
        return str(num)
    except ValueError as e:
        raise ValueError(e)


def safe_list_access(safe_list: list, index_number):
    try:
        return safe_list[index_number]

    except IndexError as e:
        raise IndexError(e)



# Working functions
print(safe_divide(5, 10))
print(safe_convert(60))
print(safe_list_access(list_access, 2))


# Error function
print(safe_divide(0, 10))
print(safe_convert("40"))
print(safe_list_access([2,3,4,5,6], 6))