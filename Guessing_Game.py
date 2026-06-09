import random

print("Hey Welcome to the Guessing Game")
print("Guess a number between 1 and 20")

while True:
    secret = random.randint(1, 20)
    print("secret number is:", secret)
    attempts = 0

    while True:
        guess = int(input("Enter the number: "))
        attempts += 1

        if guess < secret:
            print("Too low Please try again.")
        elif guess > secret:
            print("Too high Please try again.")
        else:
            print(" Congratulations!")
            print("Great Your guess is correct.")
            print("Attempts:", attempts)
            break

    again = input("Do you want to play again? (yes/no): ")

    if again.lower() != "yes":
        print("Okay, goodbye!")
        break