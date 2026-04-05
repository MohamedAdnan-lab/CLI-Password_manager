while True:
    print("--- Password Manager ---")
    option = print("""
1. Add password
2. View services
3. Retrieve password
4. Exit
""")
    user_input = input("Choose option [1-4]: ")
    data = []

    if user_input == "1":
        service = input("Service: ")
        password = input ("Password: ")
        user_info = {
            "service": service,
            "password": password
        }
        data.append(user_info)


    if user_input == "4":
        print("End")
        break