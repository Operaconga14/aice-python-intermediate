from collections import namedtuple

State= namedtuple('State', ["city", "log", "lag", "zip"])

ekiti = State("Igbara Odo", 400.5, 30.6, 12935)
ogun = State("Ota", 300.5, 40.5, 113241)

print(ogun.city)
print(ogun[0])