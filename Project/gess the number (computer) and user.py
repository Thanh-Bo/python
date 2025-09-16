import random 
def guess(x) : 
    random_number = random.randint(1 , x) 
    guess = 0 
    while guess != random_number : 
        guess = int(input("Guess number : "))
        if guess > random_number : 
            print("Sorry! Guess again , too high")
        elif guess < random_number : 
            print("Sorry! Guess again , to low")
    print("Conglatulations ! You guess the right number")
# x = int(input("Enter your x number (1 -> x) : " ))  
def computer_guess (x) : 
    low = 1 
    high = x 
    feedback = '' 
    while feedback != 'c' : 
        guess = random.randint(low , high) 
        feedback = input(f"Is number {guess} too high (h) or too low (L) or correctly (C) : ").lower()
        if feedback == 'h' : 
            high = guess - 1 
        elif feedback == 'l' : 
            low = guess + 1 
    print(f"The computer guess the number {guess} , correctly !")
computer_guess(10000)
