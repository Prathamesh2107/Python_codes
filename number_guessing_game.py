import random

secret_number = random.randint(1, 100)

attempts = 0

while True:

    guess = int(input("Guess a number between 1 and 100: "))

    attempts += 1

    if guess == secret_number:
        print("Congratulations! Correct Guess")
        print("Attempts:", attempts)
        break

    elif guess < secret_number:
        print("Too Low! Please Try Again")

    else:
        print("Too High! PleaseTry Again")