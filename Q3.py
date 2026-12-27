#Q3: Write a 'guess the number' game using a while loop and the random module that tells the player 'too high' or 'too low' and counts the tries.

import random

secret_number = random.randint(1, 100)
attempts = 0

print("Welcome to the Guess the Number Game!")
print("Guess a number between 1 and 100.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed it!")
        print("Number of tries:", attempts)
        break
