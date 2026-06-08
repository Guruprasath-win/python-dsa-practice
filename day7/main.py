import random

# Hangman stages
stages = [
    """
     -----
     |   |
         |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    --------
    """
]
print("welcome to hangman")

# Word list
word_list = ["camel", "lion", "tiger", "leopard", "elephant"]

# Random word
chosen_word = random.choice(word_list)

# Number of lives
lives = 6

# Store guessed letters
correct_letters = []

# Game control
game_over = False

print("🎮 Welcome to Hangman")

# Initial blanks
display = []

for letter in chosen_word:
    display.append("_")

print(" ".join(display))

# Main game loop
while not game_over:

    guess = input("\nGuess a letter: ").lower()

    # Already guessed check
    if guess in correct_letters:
        print("⚠ You already guessed this letter")
        continue

    # Correct guess
    if guess in chosen_word:

        correct_letters.append(guess)

        for position in range(len(chosen_word)):

            letter = chosen_word[position]

            if letter == guess:
                display[position] = guess

        print("\n✅ Correct Guess")

    # Wrong guess
    else:

        lives -= 1

        print("\n❌ Wrong Guess")
        print(stages[6 - lives])

    # Show current word
    print("Word:", " ".join(display))

    # Show remaining lives
    print("Lives left:", lives)

    # Win condition
    if "_" not in display:
        game_over = True
        print("\n🏆 You Win!")

    # Lose condition
    if lives == 0:
        game_over = True
        print("\n💀 You Lose")
        print("Correct word was:", chosen_word)