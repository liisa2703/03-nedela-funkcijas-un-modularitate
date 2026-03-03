import random

def generate_number():
    return random.randint(1, 100)


def check_guess(secret, guess):
    if guess < secret:
        return "Par mazu!"
    elif guess > secret:
        return "Par lielu!"
    else:
        return "Uzminēji!"