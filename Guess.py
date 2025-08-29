import random
secret_number = random.randint(1,100)
attempts = 0

print("Welcome to the number guessing game!")
print("I'm thinking of a number between 1 and 100:")

while True:
    guess  = int(input("Enter a Guess:"))
    attempts +=1
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulation! You have Guessed The Number in {attempts} attempts.")
        break
