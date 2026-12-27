def input_valid():
    while True:
        try:
            age = int(input("How old are you?: "))

            if age > 50 or age < 20:
                raise ValueError("Enter the right age from 20 to 50")
           
            if type(age) == "string":
                raise TypeError("{age} is s string value not number")
           
            return age
        except (ValueError, TypeError):
            print( "Invalid input! Please enter a number.")




print(input_valid())