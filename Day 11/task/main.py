import random
import os
logo=""" _     _            _    _            _    

| |   | |          | |  (_)          | |   
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   < 
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
                        _/ |               
                       |__/                
"""

def draw_cards():
    """this function returns the random cards to players from the pile of cards"""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)
def calculate_score(cards):
    """this function returns the sum of cards based on some conditions"""
    if sum(cards)==21 and len(cards)==2:
        return 0
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)
def check_win(user_score,computer_score):
    if user_score==computer_score:
        return "its a draw between both."
    elif user_score==0:
        return "you win you got the blackjack."
    elif computer_score==0:
        return "you lose, computer got  a blackjack."
    elif user_score>21:
        return "you lose , you went over the limit."
    elif computer_score>21:
        return "you win, computer went out of the limit"
    elif user_score>computer_score:
        return "you win"
    else:
        return "you lose"
def play_game():
    """this function contains actual game logic the main function"""
    os.system("clear")
    print(logo)
    user=[]
    computer=[]
    user_score=-1
    computer_score=-1
    for i in range(2):
        user.append(draw_cards())
        computer.append(draw_cards())
    game_over=False
    while not game_over:
        user_score=calculate_score(user)
        computer_score=calculate_score(computer)
        print(f"you cards {user} and total:{sum(user)}")
        print(f"computers first card {computer[0]}")
        if user_score==0 or computer_score==0 or user_score>21:
            game_over=True
        else:
            ch=input("do you want to draw a card type 'y' or 'n' to pass:")
            if ch=='y':
                user.append(draw_cards())
            else:
                game_over=True
    while computer_score!=0 and computer_score<17:
        computer.append(draw_cards())
        computer_score=calculate_score(computer)
    print(f"your final cards: {user} and total score:{user_score}")
    print(f"computer cards: {computer} and total score:{computer_score}")
    print(check_win(user_score,computer_score))
while input("do you want to play a game of blackjack type 'y' or 'n': ")=='y':
    play_game()

