def discount_pure(price, discount):
    cal = price * discount / 100
    total = price - cal
    return total

print(discount_pure(2000, 20))
