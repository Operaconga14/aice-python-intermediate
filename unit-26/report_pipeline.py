with open("cvs_new.csv", "r") as file:
    raw_data = file.readlines()

processed_data = []

for i, name in enumerate(raw_data, 1):
    clean = name.strip()
    if clean: 
        processed_data.append(f"{i:02d}. {clean}")

with open("formated_record.csv", "w", newline="") as file:
    file.write("New Formatted Data Record \n")
    file.write("=" * 30 + "\n")
    for entry in processed_data:
        file.write(entry + "\n")