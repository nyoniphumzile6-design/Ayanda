import random

# Number Guessing Game

try:
    # Generate a random number between 0 and 10
    random_number = random.randint(0, 10)

    # Ask user for their guess
    guess = int(input("Guess a number between 0 and 10: "))

    # Compare guess with random number
    if guess == random_number:
        print("Numbers Match! You guessed it right!")
    elif guess > random_number:
        print(
            f"Your chosen number is too high. The correct number was {random_number}."
        )
    else:
        print(f"Your chosen number is too low. The correct number was {random_number}.")

except ValueError:
    print("Error: Please enter a valid integer between 0 and 10.")
