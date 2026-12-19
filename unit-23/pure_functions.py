def discount_pure(price, discount):
    cal = price * discount / 100
    total = price - cal
    return total

total = 20000
def discount_impure(price, discount):
    global total
    cal = price * discount /100
    total = price - cal
    return total

print(discount_pure(2000, 20))
print(discount_impure(20000, 30))
