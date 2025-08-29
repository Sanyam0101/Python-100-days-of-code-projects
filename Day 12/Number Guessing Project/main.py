from random import randint
from art import logo

for_easy_level = 10
for_hard_level = 5


def check_answer(guess, answer, turns):
    if guess > answer:
        print("this is too high")
        return turns - 1
    elif guess < answer:
        print("this is too low")
        return turns - 1
    else:
        print("you got the answer")


def check_difficulty():
    level=input("enter your difficulity level? easy,hard")
    if level == "easy":
        return for_easy_level
    else:
        return for_hard_level

def game():
    print(logo)
    # Choosing a random number between 1 and 100.
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    print(f"Pssst, the correct answer is {answer}")

    turns = check_difficulty()

    # Repeat the guessing functionality if they get it wrong.
    guess = 0
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess the number.")
        # Let the user guess a number
        guess = int(input("Make a guess: "))
        # Track the number of turns and reduce by 1 if they get it wrong
        turns = check_answer(guess, answer, turns)
        if turns == 0:
            print("You've run out of guesses, you lose.")
            return
        elif guess != answer:
            print("Guess again.")

game()