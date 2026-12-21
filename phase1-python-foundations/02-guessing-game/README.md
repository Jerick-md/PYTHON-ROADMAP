# 🎮 Number Guessing Game

A simple **Python Number Guessing Game** where players try to guess a randomly generated number between 1 and 100. The game offers three difficulty levels: Easy, Medium, and Hard. Each difficulty level has a different number of attempts.

## 📌 What is this project?

The Number Guessing Game is a beginner-friendly Python project designed to practice fundamental programming concepts.

The computer generates a secret random number, and the player must guess it within the allowed number of attempts.

After every guess, the game provides a hint:
- **Too Low!** – Your guess is lower than the secret number.
- **Too High!** – Your guess is higher than the secret number.
- **Congratulations!** – You guessed the correct number!

## ✨ Features

- 🎲 **Random Number Generation** – Generates a random number between 1 and 100.
- 🎯 **Three Difficulty Levels** – Choose Easy, Medium, or Hard.
- 🔢 **Attempt Counter** – Tracks the number of guesses.
- 💡 **Helpful Hints** – Tells you whether your guess is too high or too low.
- 🏆 **Win/Lose Conditions** – Win by guessing correctly or lose when you run out of attempts.

## 🎚️ Difficulty Levels

| Difficulty | Maximum Attempts |
|---|---:|
| 🟢 Easy | 20 |
| 🟡 Medium | 10 |
| 🔴 Hard | 5 |

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Random Module** – Generates random numbers.

## 📥 How to Install

1. Clone this repository:

   ```bash
   git clone <your-repository-url>
   ```

2. Navigate to the project folder:

   ```bash
   cd number-guessing-game
   ```

3. Run the Python file:

   ```bash
   python main.py
   ```

## 🎮 How to Play

1. Run the program.
2. Choose your preferred difficulty:
   - Easy
   - Medium
   - Hard
3. Enter a number between 1 and 100.
4. Follow the hints:
   - Too Low!
   - Too High!
5. Continue guessing until you find the secret number or run out of attempts.

## 📚 Concepts Practiced

This project helps develop understanding of:

- Variables and data types
- User input (`input()`)
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while`)
- Random number generation (`random.randint()`)
- Counters and basic game logic
- String formatting (f-strings)

## 🚀 Future Improvements

Possible improvements for future versions:

- Add input validation.
- Allow players to restart the game.
- Add a scoring system.
- Display the remaining attempts.
- Add a leaderboard.
- Add hints based on how close the guess is to the secret number.

## 👨‍💻 Author

**Jerick T. Comedia**

Computer Science Student | Aspiring Data Scientist

---

⭐ If you enjoyed this project, feel free to explore, learn, and improve it!