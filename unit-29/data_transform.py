names = ["Jose", "boLu", "lOla", "GlORy", " Godwin"]
clean_names = [name.strip().title() for name in names]

usd = 1500
numbers = [1, 5, 10, 20, 40]
currency_converts = [num * usd for num in numbers]

print(clean_names)
print(currency_converts)