import random 

def hangman() : 
    words = ['python', 'c++', 'c', 'java', 'c#', 'javascripts']
    word = random.choice(words)
    word_letters = set(word)
    guessed_letters = set()
    tries = 6 
    print("Welcome to Hangman!")
    while len(word_letters) > 0 and tries > 0 : 
        word_display = [letter if letter in guessed_letters else '_' for letter in word] 
        print("Current word: ", ' '.join(word_display))
        print(f"You have {tries} tries left")
        guess = input("Guess a letter : ").lower()
        if guess in guessed_letters : 
            print("You already guessed that letter. Please , try again!")
        elif guess in word_letters : 
            guessed_letters.add(guess)
            word_letters.remove(guess)
            print("Correct!")
        else : 
            guessed_letters.add(guess)
            tries -= 1
            print("Wrong!")
    if tries == 0 :
        print(f"You lost ! The word was {word}.")
    else : 
        print(f"Yay , you guessed the word {word} correctly!")
hangman()


