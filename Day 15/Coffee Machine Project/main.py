from random import choice

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profit=0
choice='on'
def calculate_profit(choice):
    global profit
    if choice=='espresso':
        profit+=MENU["espresso"]['cost']
    elif choice=='latte':
        profit+=MENU["latte"]['cost']
    elif choice=="cappuccino":
        profit+=MENU["cappuccino"]['cost']
    else:
        print("wrong input")
def check_scarcity(choice):
    if choice!="espresso":
        milk=MENU[choice]['ingredients']['milk']
    water=MENU[choice]['ingredients']['water']
    coffee=MENU[choice]['ingredients']['coffee']
    if resources["water"]<water:
        print("Sorry there is not enough water.")
        return True
    elif resources["coffee"]<coffee:
        print("sorry there is no enough coffee")
        return True
    elif choice!='espresso'  and resources["milk"]<milk :
        print("there is no eough milk")
        return True
    else:
        return False



def resources1(choice1):
    if choice1=="latte":
        resources['water']-=MENU["latte"]['ingredients']['water']
        resources['milk']-=MENU["latte"]['ingredients']['milk']
        resources['coffee']-=MENU["latte"]['ingredients']['coffee']
    elif choice1=='espresso':
        resources['water']-=MENU["espresso"]['ingredients']['water']
        resources['coffee']-=MENU["espresso"]['ingredients']['coffee']
    elif choice1=='cappuccino':
        resources["water"]-=MENU["cappuccino"]['ingredients']['water']
        resources['milk']-=MENU["cappuccino"]['ingredients']['milk']
        resources['coffee']-=MENU["cappuccino"]['ingredients']['coffee']
    else :
        print("wrong input.")
def calaculate_fare(quarters,dimes,nickles,pennies,choice):
    total = 0.25 * quarters + 0.1 * dimes + 0.05 * nickles + 0.01 * pennies
    if choice=='espresso' and total>=MENU["espresso"]['cost']:
        return total-MENU["espresso"]['cost']
    elif choice=="latte" and total>=MENU["latte"]['cost']:
        return total-MENU["latte"]['cost']
    elif choice=="cappuccino" and total>=MENU["cappuccino"]['cost']:
        return total-MENU["cappuccino"]['cost']
    else :
        print("Sorry that's not enough money. Money refunded.")
        return -1

def report():
    print(f"water: {resources['water']}ml\nMilk: {resources['milk']}ml\ncoffee: {resources['coffee']}g\nMoney: ${profit}")

def coffee_machine(choice):

    if choice == 'report':
        report()
    elif choice=='off':
        return
    else:
        if not check_scarcity(choice):
            quarters=int(input("how many quarters?:"))
            dimes=int(input("how many dimes?:"))
            nickles=int(input("how many nickles?:"))
            pennies=int(input("how many pennies?:"))
            refund=calaculate_fare(quarters,dimes,nickles,pennies,choice)
            if refund>=0:
                if refund>0:
                    print(f"Here is ${round(refund,2)} dollars in change.")
                print(f"Here is your {choice}. Enjoy!")
                resources1(choice)
                calculate_profit(choice)

while choice!='off':
    choice=input("What would you like? (espresso/latte/cappuccino):").lower()
    coffee_machine(choice)

