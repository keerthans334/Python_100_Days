import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
n=int(input('enter your choice: 1.rock , 2.papper or 3.scissors\n'))
if n<1 or n>3:
    print('you typed a invalid number!.  you loose')
else:
    if n==1:
        print(rock)
    elif n==2:
        print(paper)
    elif n==3:
        print(scissors)
    rand=random.randint(1,3)
    print('computer choice is:\n')
    if rand==1:
        print(rock)
    if rand==2:
        print(paper)
    if rand==3:
        print(scissors)
    if n<0 or n>3:
        print('you typed a invalid number you loose')
    if n==1 and rand==3:
        print("You Win.")
    if n==3 and rand ==1:
        print('you lose')
    elif rand>n:
        print("you lose")
    elif n>rand:
        print('you win')
    elif n==rand:
        print('its draw')