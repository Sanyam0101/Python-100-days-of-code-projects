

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
profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
def refill_machine():
    refill = input("you want to Refill the coffee machine...?:yes or no:").lower()
    if refill == "yes":
        resources["water"] = 300  # Set water back to full capacity
        resources["milk"] = 200  # Set milk back to full capacity
        resources["coffee"] = 100  # Set coffee back to full capacity
        print("The coffee machine has been refilled.")
    else:
        print("okay then.")


def is_resource_sufficient(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            order_ingredients.update()
            print(f"Sorry there is not enough  {item}.")
            refill_machine()
            return is_resource_sufficient(order_ingredients)
    return True

def process_coins():
    print("please insert coins .")
    total = int(input("how many quarters?:"))*0.25
    total += int(input("how many dime?:"))*0.1
    total += int(input("how many nickels?:"))*0.05
    total += int(input("how many penines?:"))*0.01
    return total

def transaction_successful(money_received,drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change} in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

def make_coffee(drink_name ,order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕️. Enjoy!")


is_machine_On = True

while is_machine_On:
    choice = input("what would you like to have? (espresso/latte/cappuccino):")
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")

    else:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if transaction_successful(payment,drink["cost"]):
                make_coffee(choice ,drink["ingredients"])
