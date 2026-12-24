import os
inital_record= ["Wunmi", "Esther", "Joseph", "Kate", "Omo"]

# inital record to file
with open("new_record.txt", "w") as file:
    for initial in inital_record:
        file.write(initial + "\n")

# Let confirm the file exist
is_exist = os.path.exists("student.txt")
if is_exist:
    # Append the file with atleast two records
    with open("new_record.txt", "a") as file:
        file.write("Matthew \n")
        file.write("Oyin \n")


# read the file
with open("new_record.txt", "r") as file:
    print(file.read())