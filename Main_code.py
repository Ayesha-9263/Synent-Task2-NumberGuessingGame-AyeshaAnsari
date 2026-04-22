import random
import time

def start_guessing_game():
    print(" Welcome to the Number Guessing Game Challenge!")

    secret_number = random.randint(1, 101)
    attempts = 0
    max_attempts = 7
    guessed = False   

    while attempts < max_attempts:
        try:
            if attempts == 0:
                player_input = int(input("🎲 Try your luck! Enter a number (1-101): "))
            elif attempts < 6:
                player_input = int(input("🔁 Try another number: "))
            else:
                player_input = int(input("⚠️ Last chances! Guess carefully: "))

            print("⏳ Checking your guess...")
            time.sleep(1)

            attempts += 1

            if player_input < secret_number:
                print(" 📉 Too low! Try again")
            elif player_input > secret_number:
                print(" 📈 Too high! Try again")
            else:
                print(f" 🎉 Correct! You guessed in {attempts} attempts")
                guessed = True  
                break

        except ValueError:
            print("Invalid input! Enter a number.")

    if not guessed:
        print("❌ Game over! Better Luck Next Time.")
        print(f" 🕒 Time's up! The number was {secret_number}")

start_guessing_game()