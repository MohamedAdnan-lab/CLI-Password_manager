import json

data = []

with open("password.json", "r") as f:
    data = json.load(f)

def add_password():
    service = input("Service: ")
    password = input ("Password: ")
    user_info = {
        "service": service,
        "password": password
    }
    data.append(user_info)

def view_service():
    for service in data:
        user_service = service["service"]
        print(user_service)

def retrieve_password():
    for password in data:
        service_password = password["password"]
        print(service_password)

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
        add_password()
    
    elif user_input == "2":
        view_service()
    
    elif user_input == "3":
        retrieve_password()
    
    elif user_input == "4":
        print("End")
        break

    else:
        print("Invalid option. Please choose a number between 1 and 4.")

    with open("password.json", "w") as f:
        json.dump(data, f, indent=4)
