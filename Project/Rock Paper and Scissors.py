import random 
def play() : 
    user = input("Enter your choice ? 'r' for rock , 'p' for paper, 's' for scissors : " )
    computer = random.choice(['r', 'p', 's'])
    
    if user == computer : 
        return 'It\'s tie!'
    if is_win(user , computer)  : 
        return 'You win!' 
    return 'You lose !'
def is_win(user , computer) : 
    if (user == 'r' and computer == 's' ) or (user == 'p' and computer == 'r') \
    or (user == 's' and computer == 'p') : 
        return True 
result = play()
print(result)