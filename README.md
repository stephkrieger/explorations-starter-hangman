# Hangman: Save Bob

## Project Overview

Hangman: Save Bob is a horror-themed adaptation of the traditional
Hangman game developed using Python and Tkinter.

The player's objective is to save Bob from the entity by correctly
guessing a randomly selected secret word before time runs out or
Bob receives four punishments.

The game features custom artwork, animated blood effects, an
interactive keyboard, a countdown timer, hints, and a persistent
leaderboard that tracks the top five winning streaks.

---

## Project Status

### What Currently Works

- **Welcome Screen (`WecomePage.py`)**:
  - Fullscreen window with the option to exit fullscreen using
    the `Esc` key.
  - Animated typewriter title with blood-drip effects.
  - Display of the four custom game rules.
  - Required player name entry.
  - Automatically enables the "Save Bob." button when a name
    is entered.
  - Stores the player's name for the scoring system.
  - Interactive start and exit buttons with hover effects.
  - Animated transition into the gameplay screen.

- **Core Gameplay (`Gameplay.py`)**:
  - Randomly selects a secret word from a predefined word bank.
  - Converts secret words to uppercase.
  - Generates and updates the hidden word.
  - Checks whether selected letters are correct.
  - Reveals all occurrences of correctly guessed letters.
  - Tracks previously guessed letters.
  - Prevents duplicate guesses.
  - Tracks incorrect guesses and remaining attempts.
  - Allows a maximum of four incorrect guesses per round.
  - Detects winning and losing conditions.
  - Resets gameplay variables when a new round begins.

- **Gameplay Graphics (`Graphics.py`)**:
  - Fullscreen graphical gameplay interface.
  - Interactive QWERTY-style on-screen keyboard.
  - Individual letter boxes that reveal correctly guessed letters.
  - Disables and changes the color of previously selected keys.
  - Graphical 10-second circular countdown timer.
  - Resets the countdown after a correct guess.
  - Ends the round when the countdown expires.
  - Displays five progressive stages of Bob's punishment.
  - Animated blood-splatter effects after incorrect guesses.
  - Custom Bob and bone saw artwork.
  - Preloads character images to maintain consistent positioning.
  - Single-use hint button that reveals a correct letter.
  - Retry button that resets the current round.
  - Connects gameplay to the scoring system and final screen.
  - Manages screen navigation through a single Tkinter root window.
  - Cancels previous timers when restarting or ending a round.

- **Scoring System (`Scoring.py`)**:
  - Tracks consecutive victories through a winning streak.
  - Increases the winning streak after each successful round.
  - Resets the winning streak after a loss.
  - Determines whether a completed streak qualifies for the
    top five high scores.
  - Associates qualifying scores with the player's name.
  - Saves qualifying scores to `high_scores.txt`.
  - Uses CSV formatting to store player names and scores.
  - Sorts high scores from highest to lowest.
  - Preserves high scores between application sessions.
  - Handles invalid numerical score entries.

- **Final Screen (`FinalPage.py`)**:
  - Displays different outcomes depending on whether the player
    wins or loses.
  - Animated "Bob Survived." or "Game Over." title.
  - Animated blood-drip effects.
  - Custom drawings of Bob based on the game's outcome.
  - Reveals the correct secret word.
  - Displays the top five winning streaks.
  - Displays the player's name and current winning streak.
  - Includes the active winning streak in the displayed leaderboard.
  - Highlights leaderboard entries matching the player's name.
  - Interactive "Play Again" and "Exit" buttons.
  - Maintains the game's horror-themed visual design.

---

## How to Play

1. Launch the game.
2. Enter your name on the welcome screen.
3. Click "Save Bob." to begin.
4. Select letters using the on-screen keyboard.
5. Correct guesses reveal letters and reset the countdown.
6. Incorrect guesses result in Bob receiving a punishment.
7. Use the hint button if you need assistance. Only one hint
   is available per round.
8. Reveal the entire secret word before receiving four
   punishments or running out of time.
9. Click "Play Again" to continue playing and increase your
   winning streak.
10. Qualifying completed winning streaks are saved to the
    leaderboard when the player loses.

---

## Game Mechanics

| Action | Result |
| --- | --- |
| Correct guess | Reveals matching letters and resets the timer |
| Incorrect guess | Bob receives one punishment |
| Four incorrect guesses | Game over |
| Countdown expires | Game over |
| Successful round | Winning streak increases by one |
| Unsuccessful round | Winning streak resets to zero |
| Hint | Reveals a correct letter |
| Retry | Restarts the current round |
| Play Again | Starts a new round |
| Qualifying completed streak | Saved to the leaderboard |

---

## Scoring and Leaderboard

Unlike traditional Hangman scoring systems, Save Bob tracks
consecutive victories rather than individual letter guesses.

Each successful round increases the player's winning streak
by one. When the player loses, the completed streak is compared
against the existing leaderboard.

If the streak qualifies as one of the five highest scores,
the player's name and score are saved to `high_scores.txt`.

The leaderboard displays:

- The five highest winning streaks.
- The current player's name.
- The current player's winning streak.
- Highlighted entries belonging to the current player.

High scores are stored locally and remain available after
the application is closed.

---

## Project Structure

### Python Files

| File | Description |
| --- | --- |
| `Graphics.py` | Main application entry point, gameplay interface, keyboard, timer, animations, and screen navigation |
| `WecomePage.py` | Welcome screen, player name entry, rules, and title animations |
| `Gameplay.py` | Core game logic, word selection, guess tracking, and win/loss detection |
| `Scoring.py` | Winning streak tracking and persistent high-score management |
| `FinalPage.py` | Victory screen, game-over screen, and leaderboard |
| `test.py` | Testing sandbox |

### Image Assets

| File | Description |
| --- | --- |
| `Bob.png` | Bob's initial character sprite |
| `Bob_left_arm_missing.png` | First punishment stage |
| `botharms_leftleg_missing.png` | Second punishment stage |
| `Section 2(8).png` | Third punishment stage |
| `everything_missing.png` | Final punishment stage |
| `bone_saw.png` | Bone saw artwork |

### Generated Files

- `high_scores.txt` — Stores the top five completed winning
  streaks using CSV formatting. This file is automatically
  created when a qualifying score is saved.

---

## Technologies Used

- **Python 3** — Primary programming language.
- **Tkinter** — Graphical user interface and event handling.
- **Tkinter Canvas** — Custom graphics and animations.
- **Random** — Randomized word selection, hints, and animations.
- **CSV** — Persistent leaderboard storage.
- **OS** — File paths and image asset management.
- **Unittest Mock** — Integration of the player's name with
  the existing scoring system.

All libraries used are included in Python's standard library.
No third-party Python packages are required.

---

## Programming Concepts

This project incorporates several fundamental programming
concepts, including:

- Modular programming
- Functions and parameters
- Conditional statements
- Loops and iteration
- Lists and dictionaries
- Global and local variables
- Boolean expressions
- Event-driven programming
- Callback functions
- File input and output
- Exception handling
- Lambda functions
- Graphical user interface development
- Animation scheduling
- Persistent data storage

---

## How to Run

### Requirements

- Python 3.x
- Tkinter installed and available
- All required image assets located in the project directory

### Instructions

1. Clone or download the project repository.

2. Navigate to the project folder:

   ```bash
   cd explorations-starter-hangman/csc10FinalProject
   ```

3. Run the application:

   ```bash
   python3 Graphics.py
   ```

4. Enter your name and click "Save Bob." to begin.

Press `Esc` at any time to exit fullscreen mode.

---

## Future Improvements

- Expand the secret word bank.
- Introduce multiple difficulty levels.
- Improve compatibility across different screen resolutions.
- Add additional character animations and visual effects.
- Introduce sound effects and background music.
- Refine the countdown timer.
- Improve consistency between the displayed rules and game mechanics.
- Complete the placement of Bob's artwork on the welcome screen.
- Remove redundant screen-transition code.
- Expand automated testing for gameplay and scoring.

---

## Development Status

The core gameplay, graphical interface, welcome screen,
scoring system, final screen, and persistent leaderboard
have been implemented.

Future development will primarily focus on testing,
code optimization, accessibility, and additional features.

---

*The entity is always watching.*
