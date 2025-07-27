
import random
''' 
this is a game
in this game the computer chose a random number and user shuold guess thhe number.
player has 5 try and after that he loses the game
'''
'''
def get_help() :
    print('\nthis is a game in this game the computer chose a random number and user shuold guess thhe number.player has 5 try and after that he loses the game')

def guess_game():
    accident_number = random.randint(1, 20)
    win = False
    counter = 5

    while not win:
        user_number = input(f"Enter your guess you have {counter} try or h for help or b to break : ")
        if user_number.upper() == "H":
            print(get_help())
            continue

        elif user_number.upper() == "B".upper() :
            print("see you later")
            break
        else:
            try:
                user_number = int(user_number)
            except TypeError:
                print("wrong entry", end = " ")
                continue
            except ValueError:
                print("(wrong entry try again)", end =" ")
                continue
        counter-= 1
        if user_number == accident_number:
            win = True
            print(" yes great job you win")
            repeat_game = input("do you want to play again? y/n")
            if repeat_game == "y":
                guess_game()
            else:
                break

        elif counter == 0 :
            print("Game over")
            repeat_game = input("do you want to play again? y/n")
            if repeat_game == "y":
                guess_game()
            else:
                break
        elif abs(user_number - accident_number) <= 3 :
            print("good job so close")

        elif abs(user_number - accident_number) <= 5 :
            print("you are close")

        elif abs(user_number - accident_number) >= 8 :
            print("you are going far far away")
        else:
            print(f"try again you have {counter} chance")

guess_game()
'''

import random


def show_help():
    print('\nWelcome to the Number Guessing Game!')
    print('The computer has chosen a random number between 1 and 20.')
    print('You have 5 attempts to guess the number.')
    print('Enter "h" for help, "b" to quit the game.')

def game_over(order, record):
    record = 5 - record
    if order.lower() in ["y", "yes",""] :
        print(f"your best record is {record} try.")
        print("lets play again...")
        guess_game()
    else:
        print(f"your best record is {record} try.")
        print("Goodbye! See you next time.")


def guess_game():
    secret_number = random.randint(1, 20)
    win = False
    attempts = 5
    record = []

    print("\nI'm thinking of a number between 1 and 20...")

    while attempts > 0 and not win:
        user_input = input(f"\nYou have {attempts} attempts left. Enter your guess (or h/b): ")

        if user_input.lower() == "h":
            show_help()
            continue

        if user_input.lower() == "b":
            record.append(attempts)
            game_over("b",min(record))
            return

        try:
            guess = int(user_input)
        except ValueError:
            print("Please enter a valid number between 1 and 20!")
            continue

        attempts -= 1

        if guess == secret_number:
            record.append(attempts)
            print(f"Congratulations! You guessed the number {secret_number} correctly!")
            win = True
        else:
            difference = abs(guess - secret_number)

            if difference <= 2:
                print("Very close! Almost there!")
            elif difference <= 5:
                print("Close, but not quite right.")
            elif difference >= 10:
                print("Way off! Try a different range.")
            else:
                print("Not quite. Try again!")

    if not win:
        print(f"\nGame over! The number was {secret_number}.")

    play_again = input("\nWould you like to play again? (y/n): ")
    game_over(play_again,min(record))


# شروع بازی
print("Welcome to the Number Guessing Game!")
guess_game()