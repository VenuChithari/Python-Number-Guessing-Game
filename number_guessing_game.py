
import random

def guessing_game():

    secret_number = random.randint(1, 50)
    attempts = 7

    print("===== NUMBER GUESSING GAME =====")
    print("I selected a number between 1 and 50.")
    print("You have 7 attempts to guess it!")

    while attempts > 0:

        guess = int(input("\nEnter your guess: "))

        if guess == secret_number:
            print("Congratulations! You guessed correctly!")
            break

        elif guess > secret_number:
            print("Too High! Try a smaller number.")

        else:
            print("Too Low! Try a bigger number.")

        attempts -= 1

        print("Remaining attempts:", attempts)

    else:
        print("\nGame Over!")
        print("The correct number was:", secret_number)


guessing_game()
