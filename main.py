# --------------------------------------------- EL PYTHONCITO 🐍
from art import logo
from data import MENU, resources
import time, sys


# -----------------------------------------------------------------------------------FUNCTIONS
def user_coffee(name_coffee):
    """This function verifies that the user has chosen a coffee correctly."""
    for coffee in MENU:
        if name_coffee == coffee:
            return MENU[coffee]


def check_resources(coffe_v, user_in):
    """This function checks that resources are available."""
    water = coffe_v["ingredients"]["water"]
    coffee = coffe_v["ingredients"]["coffee"]

    if user_in != "espresso":
        milk = coffe_v["ingredients"]["milk"]

    if user_in == "espresso":
        if water_machine >= water:
            if coffee_machine >= coffee:
                return True
            else:
                print("Sorry there is not enough coffee ☕.")
                return False
        else:
            print(f"Sorry there is not enough water 💧.")
            return False
    else:
        if water_machine >= water:
            if milk_machine >= milk:
                if coffee_machine >= coffee:
                    return True
                else:
                    print(f"Sorry there is not enough coffee ☕.")
                    return False
            else:
                print(f"Sorry there is not enough milk 🥛.")
                return False
        else:
            print(f"Sorry there is not enough water 💧.")
            return False


def process_coins():
    """This function gets money from the user."""
    print("\nPlease insert coins 🪙🪙🪙.")
    num_quarters = int(input("How many quarters?: "))
    num_dimes = int(input("How many dimes?: "))
    num_nickles = int(input("How many nickles?: "))
    num_pennies = int(input("How many pennies?: "))

    return round(num_quarters * QUARTER + num_dimes * DIME + num_nickles * NICKLE + num_pennies * PENNY, 2)


def check_transaction_successful(user_m, my_coffee, user_in):
    """This function verifies that the user has enough money."""
    global money_machine
    coffee_price = coffee_values["cost"]
    user_change = 0

    if user_m >= coffee_price:
        global water_machine, milk_machine, coffee_machine

        water_machine -= my_coffee["ingredients"]["water"]
        coffee_machine -= my_coffee["ingredients"]["coffee"]

        if user_in != "espresso":
            milk_machine -= my_coffee["ingredients"]["milk"]

        money_machine += coffee_price
        user_change = round(user_m - coffee_price, 2)
        if user_change > 0:
            print(f"\nHere's ${user_change} in change.")
        return True
    else:
        print("You don't have enough money 💵😣⬆️!")
        return False


def make_coffee(coffee_user):
    """This function makes de coffee."""
    print("Preparing coffee ", end="")
    for i in range(5):
        print("☕", end="")
        sys.stdout.flush()
        time.sleep(0.5)
    print(f"\n➡️➡️➡️➡️Here is your {user_input} ☕ Enjoy it!!!")


# ---------------------------------------------------------------------------- Resources Coffee Machine
money_machine = 0
water_machine = resources["water"]
milk_machine = resources["milk"]
coffee_machine = resources["coffee"]

options = ["espresso", "latte", "cappuccino"]

QUARTER = 0.25
DIME = 0.10
NICKLE = 0.05
PENNY = 0.01
# -----------------------------------------------------------------------------------------

# TODO 1: What would you like? (Espresso/latte/cappuccino)
again = False
while not again:
    print(logo)
    user_input = input("What would you like? (espresso, latte, cappuccino): ").lower()

    # TODO 2: Turn off the Machine by entering 'off'
    if user_input == "off":
        again = True

    # TODO 3: Print report
    if user_input == "report":
        print(f"\nWater 💧: {water_machine}ml")
        print(f"Milk 🥛: {milk_machine}ml")
        print(f"Coffee ☕: {coffee_machine}g")
        print(f"Money 💵: ${money_machine}\n")

    # TODO 4: Check resources sufficient
    if user_input in options:
        coffee_values = user_coffee(user_input)
        are_there_ingredients = check_resources(coffee_values, user_input)

        # TODO 5: Process coins
        if are_there_ingredients:
            user_money = process_coins()

            # TODO 6: Check transaction successful
            ok_transaction = check_transaction_successful(user_money, coffee_values, user_input)

            # TODO 7: Make Coffee
            if ok_transaction:
                make_coffee(user_input)
    time.sleep(5)
    print("\n" * 1000)
