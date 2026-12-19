import random
print("Welcome to coin flip head or tail program")
number=random.randint(0,1)
choice=input("what do you choose heads or tails?:\n")
if number==1:
    print("Result is : Heads")
else:
    print("result is Tails")