import json

data = []

while True:
    print("--- Password Manager ---")
    option = print("""
1. Add password
2. View services
3. Retrieve password
4. Exit
""")
    user_input = input("Choose option [1-4]: ")

    if user_input == "1":
        service = input("Service: ")
        password = input ("Password: ")
        user_info = {
            "service": service,
            "password": password
        }
        data.append(user_info)

    if user_input == "2":
        print(user_info["service"])

    if user_input == "3":
        print(user_info["password"])

    if user_input == "4":
        print("End")
        break

    with open("password.json", "w") as f:
        json.dump(data, f, indent=4)
