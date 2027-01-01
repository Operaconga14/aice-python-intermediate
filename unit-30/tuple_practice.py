location = ("Lagos",200.5, 30.5, 112413 )

city, log, lag, zip = location

if city in location:
    print(city)

mr_a = 20
mr_b = 30


print("Before swapping:", mr_a, mr_b)

mr_a, mr_b = mr_b, mr_a

print("After swapping:", mr_a, mr_b)