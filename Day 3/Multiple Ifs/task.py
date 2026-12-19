print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        print("Please pay $5.")
    elif age <= 18:
        print("Please pay $7.")
    else:
        print("Please pay $12.")
    choice=input("do you want photo? please answer y for yes and n for no")
    if choice=='y':
        print("you need to pay extra 5$")
else:
    print("Sorry you have to grow taller before you can ride.")
