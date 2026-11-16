import random

def play_bounded_guessing_game():
    secret_number = random.randint(1, 10)

    for attempt in range(3):
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == secret_number:
            print("congrats you won!")
            return
        elif attempt < 2:
            print("wrong guess! try again.")

    print("game over! the secret number was", secret_number)

play_bounded_guessing_game()