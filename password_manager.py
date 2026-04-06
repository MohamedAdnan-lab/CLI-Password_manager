import json

data = []

with open("password.json", "r") as f:
    data = json.load(f)

def add_password():
    service = input("Service: ")
    password = input ("Password: ")
    if any(s["service"] == service for s in data):
        print("Service already exists. Please choose a different service.")
        return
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

def delete_service():
    service = input("What service would you like to delete? ")
    original_len = len(data)
    data[:] = [item for item in data if item["service"] != service]
    if len(data) < original_len:
        print(f"Service '{service}' has been deleted")
    else:
        print(f"Service '{service}' not found")

while True:
    print("--- Password Manager ---")
    option = print("""
1. Add password
2. View services
3. Retrieve password
4. Delete service
5. Exit
""")
    user_input = input("Choose option [1-5]: ")

    if user_input == "1":
        add_password()
    
    elif user_input == "2":
        view_service()
    
    elif user_input == "3":
        retrieve_password()
    
    elif user_input == "4":
        delete_service()

    elif user_input == "5":
        print("End")
        break

    else:
        print("Invalid option. Please choose a number between 1 and 5.")

    with open("password.json", "w") as f:
        json.dump(data, f, indent=4)
