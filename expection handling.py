while True:
    try:
        user_input = input("66: ")
        number = int(user_input)  # This can raise ValueError if input is not a number
        print(f"You entered the number: {number}")
        break  # Exit the loop if input is valid
    except ValueError:
        print("create a numbers.")
9























while True:
    try:
        user_input = input("Enter the Correct Numbeer:")
        number=int(user_input)
        print(f"Enter the Valid Number:{number}")