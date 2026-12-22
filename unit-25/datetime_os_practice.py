import datetime
import os

current_date = datetime.datetime.today()
print(f"Current Date: {current_date}")
formatted = current_date.strftime("%d/%m/%Y, %H:%M:%S")
print(f"Formatted Date: {formatted}")

now = datetime.datetime.now()
deadline = now - datetime.timedelta(days=5)
print(f"Deadline: {deadline}")


if not os.path.isdir("unit-25"):
    os.mkdir("unit-25")
    print("file created")
else:
    print("file exists")