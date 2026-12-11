import random

wrong_guesses = 0
max_attempts = 4

word_bank = [
    "survive",
    "hangman",
    "neilson",
    "smithie",
    "gardens",
    "college",
]


def create_secret_word():
    return random.choice(word_bank).upper()


def create_hidden_word(secret_word):
    hidden_word = []
    for letter in secret_word:
        hidden_word.append("_")
    return hidden_word


def check_guess(secret_word, guess):
    return guess in secret_word


def reveal_letter(secret_word, hidden_word, guess):
    for i in range(len(secret_word)):
        if secret_word[i] == guess:
            hidden_word[i] = guess
    return hidden_word


def already_guessed(guess, guessed_letters):
    return guess in guessed_letters


def add_guess(guess, guessed_letters):
    guessed_letters.append(guess)


def punish_bob():
    global wrong_guesses
    wrong_guesses += 1
    return wrong_guesses


def get_attempts_left():
    return max_attempts - wrong_guesses


def player_won(hidden_word):
    return "_" not in hidden_word


def player_lost():
    return wrong_guesses >= max_attempts


def reset_game():
    global wrong_guesses
    wrong_guesses = 0


def start_game():
    reset_game()
    secret_word = create_secret_word()
    hidden_word = create_hidden_word(secret_word)
    guessed_letters = []
    return secret_word, hidden_word, guessed_letters
