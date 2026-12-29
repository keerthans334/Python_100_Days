from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
# def coffe_machine()

mn=Menu()
cm=CoffeeMaker()
mm=MoneyMachine()
cont=True
while cont:
    choice=input(f"What would you like?{mn.get_items()}: ")
    if choice=='report':
        cm.report()
        mm.report()
    elif choice=='off':
        cont=False
    else:
        drink=mn.find_drink(choice)
        if cm.is_resource_sufficient(drink):
            if mm.make_payment(drink.cost):
                cm.make_coffee(drink)