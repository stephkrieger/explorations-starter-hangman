#scoring

import tkinter as tk
from tkinter import simpledialog
import csv
import os

# Keeps track of the current winning streak
current_streak = 0

# Creates the text file in the same folder as this Python file
SCORE_FILE = os.path.join(os.path.dirname(__file__), "high_scores.txt")


def record_win():
    """Adds one to the player's winning streak."""
    global current_streak
    current_streak += 1
    return current_streak


def load_scores():
    """Loads the top five scores from the text file."""
    scores = []

    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 2:
                    try:
                        scores.append((row[0], int(row[1])))
                    except ValueError:
                        continue

    scores.sort(key=lambda x: x[1], reverse=True)

    return scores[:5]


def save_scores(scores):
    """Saves the top five scores to the text file."""
    with open(SCORE_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(scores)


def qualifies(score):
    """Checks whether a score belongs in the top five."""
    scores = load_scores()

    if len(scores) < 5:
        return score > 0

    return score > scores[-1][1]


def record_loss(root):
    """Ends the streak and saves it if it qualifies."""
    global current_streak

    score = current_streak

    if score > 0 and qualifies(score):
        name = simpledialog.askstring(
            "New High Score!",
            f"You saved Bob {score} times in a row!\n"
            "Enter your name:",
            parent=root
        )

        if name and name.strip():
            scores = load_scores()
            scores.append((name.strip(), score))

            scores.sort(key=lambda x: x[1], reverse=True)

            save_scores(scores[:5])

    current_streak = 0


def get_top_scores():
    """Returns the top five scores."""
    return load_scores()
