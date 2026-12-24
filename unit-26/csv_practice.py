import csv
# Records
records = [
    {"Name":"Wunmi"},
    {"Name":"Esther"},
    {"Name":"Joseph"},
    {"Name":"Kate"},
    {"Name":"Omo"}
    ]

with open("cvs_new.csv", "w", newline="") as file:
    fied_name = ["Name"]

    writer = csv.DictWriter(file, fieldnames=fied_name)
    writer.writeheader()
    writer.writerows(records)

with open("cvs_new.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Name"].strip())
