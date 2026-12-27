import os

def access_file():
    try:
        with open("else_finally_raise.txt", "r") as file:
            content = file.read()
            return content
    except FileNotFoundError as e:
        raise FileNotFoundError(f"{e} not found")
    else:
        if not os.path.exists(file):
            raise FileNotFoundError("No file like that ") 



print(access_file())