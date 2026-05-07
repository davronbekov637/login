
import json
from datetime import datetime

while True:
    username = input("Username: ")
    password = input("Password: ")

    if username == "ruslonebek" and password == "528":

        login = {
            "username": username,
            "password": len(password) * "x",
            "time": datetime.now()
        }

        with open("login.JSON", "w", encoding="UTF-8") as file:
            json.dump(login, file, ensure_ascii=False, indent=5)

        print("login yuborildi")
        break
    else:
        print("Username or pasword incorrect!")