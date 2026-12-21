import random

print('------WELCOME TO THE GUESSING GAME------')

attempts = 0
easy = 20
medium = 10
hard = 5

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

#ask user for difficulty level
difficulty = input("Choose difficulty (🟢 easy, 🟡 medium, 🔴 hard): ").lower()

#Update the maximum number of attempts based on the chosen difficulty level
if difficulty == "easy":
    max_attempts = easy
elif difficulty == "medium":
    max_attempts = medium
elif difficulty == "hard":
    max_attempts = hard

# Keep track of the number of attempts
guess = int(input("🤖 Guess a number between 1 and 100: "))

# Loop until the user guesses the correct number or runs out of attempts
while attempts < max_attempts:
    attempts += 1

    if guess < secret_number:
        print("😫 Too low! Try again.")
    elif guess > secret_number:
        print("😲 Too high! Try again.")
    else:
        print(f"☺️🎉 Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
        break

    if attempts < max_attempts:
        guess = int(input("🤖 Guess a number between 1 and 100: "))
    else:
        print(f"😵 Sorry, you've reached the maximum number of attempts. The secret number was {secret_number}.")
