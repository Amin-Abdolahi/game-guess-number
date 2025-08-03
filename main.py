import random

def guess(x):
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number:
        guess = int(input(f'Guess a number between 1 and {x}: '))
        if guess < random_number:
            print('Sorry, guess again. Too low.')
        elif guess > random_number:
            print('Sorry, guess again. Too high.')

    print(f'Yay, congrats. You have guessed the number {random_number} correctly!!')

def computer_guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c':
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low  # could also be high b/c low = high
        feedback = input(f'Is {guess} too high (H), too low (L), or correct (C)?? ').lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1

    print(f'Yay! The computer guessed your number, {guess}, correctly!')

# my solution

def guess_number():
    print("Welcome to the Guess the Number Game!")
    game_rules = "in this game you have to choose a number between two numbers and the computer will try to guess it."
    print(game_rules)

    lower_bound = int(input("Enter the first number: ")) # get lower bound
    upper_bound = int(input("Enter the second number: ")) # get upper bound
    print(f"Please think of a number between {lower_bound} and {upper_bound}.")
    guess =  ((upper_bound - lower_bound)// 2) + lower_bound
    attempts = 0
    while True:
        # Make a guess
        print(f"Is {guess} your number?")
        feedback = input("Enter 'h' for too high, 'l' for too low, or 'c' for correct: ").lower()

        # Provide feedback
        if feedback == 'h': # If the guess is too high
            attempts += 1
            upper_bound = guess
            guess = ((upper_bound - lower_bound) // 2) + lower_bound

        elif feedback == 'l':   # If the guess is too low
            attempts += 1 
            lower_bound = guess
            guess = ((upper_bound - lower_bound) // 2) + lower_bound

        elif feedback == 'c':   # If the guess is correct
            print(f"Yay! The computer guessed your number, {guess}, correctly after {attempts} attempts!")
            break
        


computer_guess(1000) #number is 528 (1, 1000)=> first run succses after 7 tries and the second run after 12 tries.
guess_number() # number is 528 (1, 1000) => allways success after 9 tries.