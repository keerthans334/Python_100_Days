import random
logo="""  ________                              ___________.__              _______               ___.                 
 /  _____/ __ __   ____   ______ ______ \__    ___/|  |__   ____    \      \  __ __  _____\_ |__   ___________ 
/   \  ___|  |  \_/ __ \ /  ___//  ___/   |    |   |  |  \_/ __ \   /   |   \|  |  \/     \| __ \_/ __ \_  __ \
\    \_\  \  |  /\  ___/ \___ \ \___ \    |    |   |   Y  \  ___/  /    |    \  |  /  Y Y  \ \_\ \  ___/|  | \/
 \______  /____/  \___  >____  >____  >   |____|   |___|  /\___  > \____|__  /____/|__|_|  /___  /\___  >__|   
        \/            \/     \/     \/                  \/     \/          \/            \/    \/     \/       """

guessing_number=random.randint(1,100)
def check_range(numb):
    """the function the checks the range in which the number comes in"""
    if numb==guessing_number:
        return True
    elif numb>guessing_number:
        print("Too high.")
        return False
    else:
        print("too Low")
        return False
def play_game():
    """this function has the actual logic for guess the number game"""
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking the number between 1 and 100.")
    difficulty=input("Choose the difficulty 'easy' or 'hard'.: ")
    chances=0
    if difficulty=='easy':
        chances=10
    else:
        chances=5
    while chances!=0:
        print(f"you have {chances} attempts remaining to guess the answer")
        numb=int(input("make a guess: "))
        if check_range(numb):
            print(f"you got it , The Answer was {guessing_number}.")
            break
        else:
            print("guess Again.")
            chances-=1
        if chances==0:
            print("you ran out of attempts you lose.")
            break

while input("Do you want to Play  Guess The Number Game 'y' or 'n': ")=='y':
    play_game()


