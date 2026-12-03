MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18
        },
        "cost": 1.5
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 18
        },
        "cost": 3.0
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

Money = 0

def enough_resources(drink_makeup):
    for item in drink_makeup:
        if drink_makeup[item] > resources[item]:
            print(f"Sorry, not enough {item}")
            return False
    return True

def process_coins():
    print("Please Insert Coins.")
    quarter = float(input("Quarter: "))
    dime = float(input("Dime: "))
    nickle = float(input("Nickle: "))
    penny = float(input("Penny: "))
    amount = quarter * 0.25 + dime * 0.10 + nickle * 0.05 + penny * 0.01
    amount = round(amount, 2)
    return amount

def transaction_successful(amount_paid, drink_price):
    """Return True if amount paid is sufficient and return false for insufficient payment"""
    if amount_paid < drink_price:
        print("Sorry, not enough money. Here is your money back.")
        return False
    elif amount_paid >= drink_price:
        change = amount_paid - drink_price
        change = round(change, 2)
        if change > 0:
            print(f"Here is your change: ${change}.")
        global Money
        Money += drink_price
    return True



def make_coffee(drink_name, drink_ingredients:dict[str, int]):
    for item in drink_ingredients:
        resources[item] -= drink_ingredients[item]
    print(f"Here is your {drink_name} ☕. Enjoy your drink.")


# this defines the state of the machine, whether it is on or off
is_machine_on = True

while is_machine_on:
    # TODO 1. Prompt user by asking for their choice of drink
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    # TODO 2. Turn off the Coffee Machine by entering "off" to the prompt
    if choice == "off":
        is_machine_on = False

    # TODO 3. Print Report
    elif choice == "report":
         for key, value in resources.items():
             print(f"{key}: {value}")
         print(f"Money: {Money}")

    elif choice == "espresso" or choice == "latte" or choice == "cappuccino":
        drink = MENU[choice]
        # TODO 4. Check Resources Sufficient
        if enough_resources(drink["ingredients"]):
            # TODO 5. Process Coins
            payment = process_coins()
            # TODO 6. Check Transaction Successful?
            price = drink["cost"]
            if transaction_successful(payment, price):
                # TODO 7. Make Coffee.
                make_coffee(choice, drink["ingredients"])

    else:
        print("Sorry, that is not a valid choice.")
