import random
print("welcome to higher lower game")
data = [
    {
        "name": "Instagram",
        "followers": 346,
    },
    {
        "name": "Cristiano Ronaldo",
        "followers": 215,
    },
    {
        "name": "Ariana Grande",
        "followers": 183,
    },
    {
        "name": "Dwayne Johnson",
        "followers": 181,
    },
    {
        "name": "Selena Gomez",
        "followers": 174,
    },
    {
        "name": "Taylor Swift",
        "followers": 171,
    },
    {
        "name": "Kim Kardashian",
        "followers": 167,
    },
    {
        "name": "Beyoncé",
        "followers": 166,
    }
]
score = 0
game_should_continue = True
comparison_a = random.choice(data)
while game_should_continue:
    comparison_b = random.choice(data)
    while comparison_a == comparison_b:
        comparison_b = random.choice(data)
    print(f"Compare A: {comparison_a['name']}")
    print("vs")
    print(f"Compare B: {comparison_b['name']}")
    user_guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    if user_guess == "a":
        if comparison_a["followers"] > comparison_b["followers"]:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}.")
    elif user_guess == "b":
        if comparison_b["followers"] > comparison_a["followers"]:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}.")
    else:
        print("Invalid input. Please type 'A' or 'B'.")
    if comparison_a["followers"] > comparison_b["followers"]:#to keep the higher one for the next round
        comparison_a = comparison_a
    else:       
        comparison_a = comparison_b#to keep the higher one for the next round