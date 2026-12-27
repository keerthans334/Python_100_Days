import random
import os
from art import logo,vs
from game_data import data
#function to compare the followers of two influencers and return the  highest followed influencer
def compare(a_followers,b_followers):
    """this function compares the two influencers"""
    if a_followers['follower_count']>b_followers['follower_count']:
        return 'a'
    else:
        return 'b'

#function to take to random influencers to compare
def initialize(account_a):
    """this function is used to randomly pick influencers from data list"""
    account_b=random.choice(data)
    if account_a['name']==account_b['name']:
        account_b=random.choice(data)
    return account_b

def play_game():
    point=0
    account_a=random.choice(data)
    answer=True
    while answer:
        print(logo)
        print(f"compare A: {account_a['name']}, {account_a['description']}, {account_a['country']}")
        print(vs)
        account_b=initialize(account_a)
        print(f"compare B: {account_b['name']}, {account_b['description']}, {account_b['country']}")
        ch=input("Who has more followers 'A' or 'B'?").lower()
        if compare(account_a,account_b)==ch:
                point+=1
                print(f"you are Right! Current score: {point}")
                if ch=='a':
                    account_a=account_b
                else:
                    account_a=account_a
        else:
                print("\n"*30)
                print(logo)
                print(f"Sorry that's wrong . Final Score:{point}")
                answer=False


play_game()
# hi this commit one
# this is commit two
# this is commit three
# this is commit four
#this is commit five