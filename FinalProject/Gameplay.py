
import tkinter as tk
from tkinter import messagebox

wrong_guesses = 0
max_attempts = 5

SecretWord = ""
GuessedLetters = []


def CreateSecretWord():
    global SecretWord
    SecretWord = "Smith" #change this to be random/mutable later
    return SecretWord


def PrintSecretWord(Word):
    DisplayWord = ""
    for letter in Word:
        if letter.lower() in GuessedLetters:
            DisplayWord += letter + " "
        else:
            DisplayWord += "_ "
    return DisplayWord


def create_gameplay(root):
    global wrong_guesses, GuessedLetters

    wrong_guesses = 0
    GuessedLetters = []
    Word = CreateSecretWord()

    game_frame = tk.Frame(root, bg="gray")
    game_frame.pack(fill="both", expand=True)

    title = tk.Label(
        game_frame,
        text="Save Bob.",
        font=("Courier", 48, "bold"),
        fg="#8a0303",
        bg="gray"
    )
    title.pack(pady=40)

    DisplaySecretWord = tk.Label(
        game_frame,
        text=PrintSecretWord(Word),
        font=("Courier", 36, "bold"),
        fg="#4A0404",
        bg="gray"
    )
    DisplaySecretWord.pack(pady=20)

    attempts_label = tk.Label(
        game_frame,
        text=f"Wrong guesses: {wrong_guesses}/{max_attempts}",
        font=("Courier", 18),
        fg="#4A0404",
        bg="gray"
    )
    attempts_label.pack(pady=10)

    guess_entry = tk.Entry(
        game_frame,
        font=("Courier", 20),
        width=5
    )
    guess_entry.pack(pady=10)

    def Guess():
        global wrong_guesses

        UserInput = guess_entry.get().strip().lower()
        guess_entry.delete(0, tk.END)

        if len(UserInput) != 1 or not UserInput.isalpha():
            return

        if UserInput in GuessedLetters:
            return

        GuessedLetters.append(UserInput)

        if UserInput not in Word.lower():
            wrong_guesses += 1

        DisplaySecretWord.config(text=PrintSecretWord(Word))
        attempts_label.config(
            text=f"Wrong guesses: {wrong_guesses}/{max_attempts}"
        )

        if all(letter.lower() in GuessedLetters for letter in Word):
            messagebox.showinfo("You Win!", "You saved Bob!")
        elif wrong_guesses >= max_attempts:
            messagebox.showinfo("Game Over", f"The word was {Word}.")

    guess_button = tk.Button(
        game_frame,
        text="Guess",
        font=("Courier", 18, "bold"),
        command=Guess
    )
    guess_button.pack(pady=15)

    guess_entry.bind("<Return>", lambda event: Guess())

    return game_frame
