# Hangman: Save Bob

## Project Overview

Hangman: Save Bob is a horror-themed adaptation of the traditional
Hangman game developed using Python and Tkinter. The player's goal
is to save Bob from the entity by correctly guessing a randomly
selected secret word before time runs out or Bob receives four
punishments.

The game features custom artwork, animated blood effects, an
interactive keyboard, a countdown timer, hints, and a persistent
leaderboard that tracks the top five winning streaks.

---

## Project Status

### What Currently Works

- **Welcome Screen (`WecomePage.py`)**:
  - Fullscreen window with the ability to exit fullscreen using
    the `Esc` key.
  - Animated typewriter title with blood-drip effects.
  - Display of the four custom game rules.
  - Required player name entry.
  - The "Save Bob." button remains disabled until the player
    enters a valid name.
  - Stores the player's name for the scoring system and leaderboard.
  - Interactive start and exit buttons with hover effects.
  - Animated transition from the welcome screen to gameplay.

- **Core Gameplay (`Gameplay.py`)**:
  - Randomly selects a secret word from a predefined word bank.
  - Converts secret words to uppercase.
  - Creates and updates the hidden word.
  - Validates letter guesses.
  - Reveals all occurrences of correctly guessed letters.
  - Tracks previously guessed letters and prevents duplicate guesses.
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
  - Ends the round if the countdown expires.
  - Displays five progressive stages of Bob's punishment.
  - Animated blood-splatter effects following incorrect guesses.
  - Custom Bob and bone saw artwork.
  - Preloads character images and maintains consistent image placement.
  - Includes a single-use hint button that reveals a correct letter.
  - Includes a retry button that starts a new round.
  - Connects gameplay outcomes to the scoring system and final screen.
  - Cancels the previous countdown when restarting or ending a round.

- **Scoring System (`Scoring.py`)**:
  - Tracks the player's consecutive winning streak.
  - Increases the streak by one after each successful round.
  - Resets the winning streak after a loss.
  - Determines whether a completed streak qualifies for the
    top five high scores.
  - Uses the player's name entered on the welcome screen.
  - Saves qualifying scores to `high_scores.txt`.
  - Uses CSV formatting to store player names and scores.
  - Loads and sorts saved scores from highest to lowest.
  - Preserves high scores between application sessions.
  - Handles invalid numerical score entries.

- **Final Screen (`FinalPage.py`)**:
  - Displays different screens depending on whether the player
    wins or loses.
  - Animated "Bob Survived." or "Game Over." title.
  - Animated blood-drip effects.
  - Custom canvas drawings of Bob based on the game's outcome.
  - Reveals the correct secret word.
  - Displays the top five winning streaks.
  - Displays the player's name and current winning streak.
  - Includes the active winning streak in the displayed leaderboard
    when it qualifies.
  - Highlights leaderboard entries matching the player's name.
  - Includes functional "Play Again" and "Exit" buttons.
  - Maintains the game's horror-themed visual design.

---

## Remaining Improvements

- **Display Utilities (`display.py`)**:
  - Correct remaining syntax errors and inconsistent variable names.
  - Consolidate repeated button and title creation functions.
  - Integrate reusable display functions into the other modules.

- **Welcome Screen (`WecomePage.py`)**:
  - Complete the placement of Bob's welcome screen image.
  - Remove redundant screen-transition code.
  - Update the displayed rules to accurately describe the
    countdown's game-over behavior.

- **Screen Navigation (`Main.py`)**:
  - Update or remove the previous main controller, since
    `Graphics.py` currently handles screen navigation.
  - Standardize module names and imports.

- **General Improvements**:
  - Expand the secret word bank.
  - Test the interface across different screen sizes.
  - Test timer accuracy and edge cases.
  - Test repeated gameplay and leaderboard persistence.
  - Remove unused imports and redundant code.
  - Continue improving code organization and documentation.

---

## How to Play

1. Launch the game.
2. Enter your name on the welcome screen.
3. Click "Save Bob." to begin.
4. Select letters using the on-screen keyboard.
5. Correct guesses reveal letters and reset the countdown.
6. Incorrect guesses result in Bob receiving a punishment.
7. Use the hint button if you need help. Only one hint is
   available per round.
8. Reveal the entire secret word before receiving four
   punishments or running out of time.
9. Continue playing to increase your winning streak.
10. Qualifying winning streaks are saved to the leaderboard
    when the streak ends in a loss.

---

## Scoring System

The scoring system is based on consecutive victories rather than
individual letter guesses.

| Action | Result |
| --- | --- |
| Correct letter | Reveals matching letters and resets timer |
| Incorrect letter | Bob receives one punishment |
| Successful round | Winning streak increases by one |
| Four incorrect guesses | Game over |
| Timer expires | Game over |
| Losing a round | Winning streak resets to zero |
| Qualifying completed streak | Saved to the leaderboard |
| Hint | Reveals one correct letter |

The five highest completed winning streaks are stored locally
in `high_scores.txt`.

---

## Project Structure

### Python Files

| File | Purpose |
| --- | --- |
| `Graphics.py` | Primary entry point, gameplay interface, timer, keyboard, animations, and screen navigation |
| `WecomePage.py` | Welcome screen, player name entry, rules, and title animations |
| `Gameplay.py` | Secret word selection, guess validation, and core game logic |
| `Scoring.py` | Winning streak tracking and persistent high-score management |
| `FinalPage.py` | Victory screen, game-over screen, and leaderboard |
| `display.py` | Reusable UI helper functions (under development) |
| `Main.py` | Previous application controller |
| `test.py` | Testing sandbox |

### Image Assets

| File | Purpose |
| --- | --- |
| `Bob.png` | Bob's initial character sprite |
| `Bob_left_arm_missing.png` | First punishment stage |
| `botharms_leftleg_missing.png` | Second punishment stage |
| `Section 2(8).png` | Third punishment stage |
| `everything_missing.png` | Final punishment stage |
| `bone_saw.png` | Bone saw artwork |

### Generated Files

- `high_scores.txt` — Stores the top five completed winning
  streaks using CSV formatting. Created automatically when
  a qualifying score is saved.

---

## Technologies Used

- Python 3
- Tkinter — Graphical user interface
- Tkinter Canvas — Custom graphics and animations
- Random — Word selection, hints, and randomized visual effects
- CSV — Persistent high-score storage
- OS — File paths and asset management
- Unittest Mock — Integration of the player's name with the
  existing scoring system

No third-party Python packages are required.

---

## How to Run

### Requirements

- Python 3.x
- Tkinter
- All required image assets located in the project directory

### Instructions

1. Navigate to the project folder:

   ```bash
   cd explorations-starter-hangman/csc10FinalProject
   ```

2. Launch the game:

   ```bash
   python3 Graphics.py
   ```

3. Enter your name and click "Save Bob." to begin.

Press `Esc` to exit fullscreen mode.

---

## Development Status

The core game, graphical interface, scoring system, and
leaderboard have been implemented. Remaining development
primarily focuses on testing, code cleanup, reusable UI
functions, and interface improvements.

---

*The entity is always watching.*
