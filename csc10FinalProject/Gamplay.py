import random

wrong_guesses = 0
max_attemps = 5

#create word bank to draw from
word_bank = [
    "survive",
    "hangman",
    "neilson",
    "smithie",
    "gardens",
    "college",
]
#create secret word function 
def create_secret_word():
    return random.choice(word_ban).upper()

#create the hidden word function 
def create_hidden_word(secret_word):
    hidden_word = []
    for letter in secret_word:
    hidden_word.append("_")
    return hidden_word
#Check letters 
def check_guess(secret_word, guess):
    return guess in secret_word
#update the hidden word
def reveal_letter(secret_word, hidden_word, guess):
    for i in range(len(secret_word)):

        if scret_word[i] == guess:
            hidden_word[i] = guess
    return hidden_word
#stop the user from guessing the same thing twice 
def already_guessed(guess, guessed_letters):
    return guess in guessed_letters
#Storing the guess in the computer by punishing bob    
def add_guess(guess, guessed_letters):
    guessed_letters.append(guess) 

def punish_bob():
    global wrong_guesses 
    wrong_guesses += 1 
    return wrong_guesses 
#show remaining attempts 

def get_ attempts_left():
    return max_attempts - wrong_guesses 
#check if won 
def player_won(hidden_word):
    return "_" not in hidden_word

#check if lost 
def player_lost():
    return wrong_guesses >= max_attempts 

#once finished make sure the game can be played again 
def reset_game():
    global wrong_guesses
    wrong_guesses = 0 

#start the new game 

def start_game():
    reset_game()
    secret_word = create_secret_word()
    hidden_word = create_hidden_word(secret_word)
    guessed_letters = [] 
    return secret_word, hidden_word, guessed_letters
    


    



def start_game(parent_frame):
    
        
