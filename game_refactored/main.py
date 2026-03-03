from game_logic import generate_number, check_guess
from ui import get_user_guess, show_message

def play_game():
    secret = generate_number()
    while True:
        guess = get_user_guess()
        result = check_guess(secret, guess)
        show_message(result)
        if result == "Uzminēji!":
            break

if __name__ == "__main__":
    play_game()