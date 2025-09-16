while True:
    user_input = input("Enter a number between 1 and 10: ")
    
    if not user_input.isdigit():
        print("Invalid input. Please enter a number.")
        continue  # Skip the rest of the loop and ask for input again
    
    number = int(user_input)
    
    if 1 <= number <= 10:
        print(f"Valid number entered: {number}")
        break  # Exit the loop since valid input is received
    else:
        print("Number not in range. Please enter a number between 1 and 10.")
        continue  # Skip the rest of the loop and ask for input again
