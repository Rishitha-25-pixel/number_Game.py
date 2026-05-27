import random

print("=== Number Guessing Game ===")

secret_number = random.randint(1, 100)
attempts = 5

for i in range(attempts):
    guess = int(input(f"Attempt {i+1}: Enter your guess (1-100): "))

    if guess == secret_number:
        print("Congratulations! You guessed the number correctly.")
        break

    elif guess < secret_number:
        print("Too low!")

    else:
        print("Too high!")

else:
    print("Game Over!")
    print("The correct number was:", secret_number)