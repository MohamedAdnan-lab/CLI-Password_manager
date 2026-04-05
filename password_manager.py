while True:
    print("--- Password Manager ---")
    option = print("""
1. Add password
2. View services
3. Retrieve password
4. Exit
""")
    user_input = input("Choose option [1-4]: ")

    if user_input == "4":
        print("End")
        break