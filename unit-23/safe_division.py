def safe_divide(a, b):
    if b == 0:
        return None, f"{b} number cannot divide {a}"
    else:
        return a/b, None


print(safe_divide(3,0))
print(safe_divide(5,3))
