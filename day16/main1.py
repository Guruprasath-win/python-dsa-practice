class coffeemachine:
    def __init__(self):
        self.report= {
            "water": 300,
            "milk": 200,
            "coffee": 100
        }
        self.menu = {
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
    def show_report(self):
        print(f"Water: {self.report['water']}ml")
        print(f"Milk: {self.report['milk']}ml")
        print(f"Coffee: {self.report['coffee']}g")
    def coins(self):
        print("Insert coins")
        quarters = int(input("How many quarters?: "))
        dimes = int(input("How many dimes?: "))
        nickels = int(input("How many nickels?: "))
        pennies = int(input("How many pennies?: "))
        total = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
        return total
    def make_coffee(self):
        choice=(input("What do you want? (americano/latte/cappuccino/report): "))
        if choice == "report":
            self.show_report()
        elif choice in self.menu:
            total=self.coins()
            price = self.menu[choice]["price"]
            if total >= price:
                change = total - price
                self.report["water"] -= self.menu[choice]["water"]
                self.report["milk"] -= self.menu[choice]["milk"]
                self.report["coffee"] -= self.menu[choice]["coffee"]
                print(f"Here is your change: ${change:.2f}")#float formatting to 2 decimal places
                print(f"Here is your {choice}")
            else:
                print("Sorry, that's not enough money. Money refunded.")
guru=coffeemachine()#create an instance of the coffeemachine class
guru.make_coffee()#call the make_coffee method to start the program
another_coffee = "yes"#to keep the loop running until the user says no
while another_coffee == "yes":
    another_coffee = input("Do you want another coffee? (yes/no): ")
    if another_coffee == "yes":
        guru.make_coffee()