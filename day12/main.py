print('''                             
e   e eeee e     e     eeeee 
8   8 8    8     8     8  88 
8eee8 8eee 8e    8e    8   8 
88  8 88   88    88    8   8 
88  8 88ee 88eee 88eee 8eee8 
                              ''')
print("welcome to number guessing game")
print("I am thinking of a number between 1 and 100")
choose_number=input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
if choose_number=="easy":
    print("you have 10 attempts to guess the number")
elif choose_number=="hard":    
    print("you have 5 attempts to guess the number")
import random
number=random.randint(1,100)
attempts=0
if choose_number=="easy":
    attempts=10
elif choose_number=="hard":
    attempts=5
while attempts>0:
    guess=(input("Make a guess: "))
    guess=int(guess)
    if guess>number:
        print("Too high")
        attempts-=1
        print(f"You have {attempts} attempts remaining to guess the number.")
    elif guess<number:
        print("Too low")
        attempts-=1
        print(f"You have {attempts} attempts remaining to guess the number.")
    else:
        print(f"You got it! The answer was {number}.")
        break
if attempts==0:
    print("You've run out of guesses, you lose.")


