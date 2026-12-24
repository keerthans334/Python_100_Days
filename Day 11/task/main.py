import os
import random
from operator import truediv

logo=""".------. _     _            _    _            _    

|A_  _ |. |   | |          | |  (_)          | |   
|( \/ ).-----. | |__   __ _  ___| | ___  __ _  ___| | __ 
| \  /|K /\  | | '_ \ / _` |/ __| |/ / |/ _` |/ __| |/ / 
|  \/ | /  \ | | |_) | (_| | (__|   <| | (_| | (__|   <  
`-----| \  / | |_.__/ \__,_|\___|_|\_\ |\__,_|\___|_|\_\ 

      |  \/ K|                        _/ |                
      `------'                       |__/                 
"""
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
cont=True
user=[]
machine=[]
user.append(random.choice(cards))
user.append(random.choice(cards))
machine.append(random.choice(cards))
machine.append(random.choice(cards))
print(f"your cards: {user}\nComputer's cards: {machine}")
while cont:
    print("do you want to play a game of black jack? type 'y' or 'no': ")
    def count_score():
        user.append(random.choice(cards))
        return sum(user)
    def check_win_user(total):
        if total==21:
            return(True)
        elif len(machine)==len(user) and   sum(machine)<total<21:
            return True
        else :
            return False
    def check_win_machine(total):
        if total==21:
            return True
        elif sum(user)>total<21:
            return True
        else:
            False
    def calculate_score()


    ch=input("type 'y' to draw another card , type 'n' to pass.")
    if ch=='y':
        if check_win_user(count_score()):
            print(f"your final hand: {user}")
            print(f"computer final hand: {machine}")
            print(f"you win")
            break
        else:
            while len(machine)!=len(user):
                machine.append(random.choice(cards))
                if(check_win_machine(sum(machine)):
