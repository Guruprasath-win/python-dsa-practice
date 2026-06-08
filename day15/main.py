print("Welcome to Coffee Shop")

report = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

menu = {
    "americano": {
        "price": 2.0,
        "water": 100,
        "milk": 50,
        "coffee": 20
    },
    "latte": {
        "price": 2.5,
        "water": 150,
        "milk": 100,
        "coffee": 25
    },
    "cappuccino": {
        "price": 3.0,
        "water": 200,
        "milk": 150,
        "coffee": 30
    }
}

while True:

    choice = input("What do you want? (americano/latte/cappuccino/report): ")

    if choice == "report":
        print(report)
    
    elif choice in menu:

        print("Insert coins")

        quarters = int(input("How many quarters?: "))
        dimes = int(input("How many dimes?: "))
        nickels = int(input("How many nickels?: "))
        pennies = int(input("How many pennies?: "))

        total = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)

        price = menu[choice]["price"]

        if total >= price:

            change = total - price

            report["water"] -= menu[choice]["water"]
            report["milk"] -= menu[choice]["milk"]
            report["coffee"] -= menu[choice]["coffee"]

            print(f"Here is your change: ${change:.2f}")#float formatting to 2 decimal places
            print(f"Here is your {choice}")

        else:
            print("Sorry, not enough money. Money refunded.")

    else:
        print("Invalid choice")