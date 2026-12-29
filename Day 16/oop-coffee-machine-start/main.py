from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
# def coffe_machine()

mn=Menu()
cm=CoffeeMaker()
mm=MoneyMachine()
cont=True
def start():
    choice=input(print(f"What would you like?.{mn.get_items()}:"))
    if choice=='report':
        cm.report()
    elif choice=='off':
        global cont
        cont=False
    else:       
        print("enter the amount.")
        quaters=int(input('how many quaters:'))
        dimes=int(input("enter how many dimes:"))
        nickles=int(input('enter how many nickles:'))
        pennies=int(input('enter how many pennies:'))
        total=0.25*quaters+0.1*dimes+0.05*nickles+0.01*pennies
        if cm.is_resource_sufficient(choice):
            if mm.make_payment(total):
                cm.make_coffee(choice)
while cont:
     start()