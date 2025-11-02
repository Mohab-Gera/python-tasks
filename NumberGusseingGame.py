import random 

attempts = 7


print("""Welcome to Number Gusseing Game!
         I'm thinking of a number between 1 and 100.
         you have 7 attempts.""")

random_number = random.randint(1, 10)
while True:
    
    for i in range(1, attempts + 1):
        guess = input(f"Attempt {i} - your guess: ")
        if guess.isdigit():
            guess = int(guess)
            if guess == random_number:
                print(f"congratulations! you guessed it in {i} attempts !")
            if not guess == random_number:
                if guess > random_number:
                    print(f"Too high! Try again.")
                if guess < random_number:
                    print(f"Too low! Try again.")
    resume = input("play again? (yes/no): ")
    if resume.lower() == "no":
        break
                
        