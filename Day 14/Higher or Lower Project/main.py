from art import logo, vs
from game_data import data
import random


def followers(account):
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name},a {account_descr},from {account_country}"

def check_answer(user, a_follower, b_follower):
    if a_follower > b_follower:
        return user == "A"
    else:
        return user == "B"


print(logo)
score = 0
should_game_continue = True
account_b = random.choice(data)

while should_game_continue:

    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {followers(account_a)}")
    print(vs)
    print(f"Against b: {followers(account_b)}")

    user_guess =input("Who has more followers? Type 'A' or 'B': ").lower()

    print("\n"*20)
    print(logo)

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_user_correct = check_answer(user_guess, a_follower_count, b_follower_count)

    if is_user_correct:
        score += 1
        print(f"you are right current score is:{score}")

    else:
        print(f"Sorry, that's wrong. Final score: {score}.")
        should_game_continue = False




