## Project Status

### What Currently Works (`WecomePage.py`)
- **Fullscreen Window Setup**: Launches a fullscreen window (`Esc` key exits fullscreen mode).
- **Typewriter & Drip Animation**: Types out `"Hangman"` letter-by-letter on a `tk.Canvas` and spawns animated blood drips at ~30 FPS.
- **Rules Display**: Renders the 4 custom game rules in the bottom-left corner.
- **Interactive Start & Exit Buttons**:
  - **Exit Button**: Closes the application cleanly (`root.destroy`) and includes hover color effects.
  - **Save Bob Button**: Plays a drip animation on click, disables the button, and destroys the welcome frame after 1.2 seconds to transition out.
- **Image Loading**: Loads `bob.png` into memory via `tk.PhotoImage`.

### What Needs to Be Coded / Fixed
- **Welcome Screen Image Placement (`WecomePage.py`)**: `art_label` is created in `extra_art()`, but `.place()` or `.pack()` is missing, so Bob's image is not yet visible on screen. Also update `tk.PhotoImage(file="bob.png")` to use the `img_path` variable already defined above it so it works from any directory.
- **Main Game Screen (`Graphics.py`)**:
  - Fix indentation errors inside `create_window_graphics()`.
  - Remove copied welcome-screen calls (`animate_text`, `show_rules`, `extra_art`) and replace them with the gameplay layout.
  - Build the **on-screen A–Z keyboard** using your defined palette (`keyboard_background`, `key_color`, `correct_guess_key`) and add the fade-out effect for correct guesses.
  - Add the **word blank display** (`_ _ _ _`) and **Bob's punishment/hangman stage area** (`bob_background` — note: add `#` to `"#432C16"`).
- **Core Game Logic (`Gamplay.py`)**:
  - Implement random word selection from a word bank.
  - Build the **10-second countdown timer** per turn that penalizes the player if time runs out.
  - Handle letter validation, tracking guessed letters, and checking win/loss conditions.
- **Scoring & End Screen (`Scoring.py`, `FinalPage.py`)**:
  - Track remaining attempts/time and calculate final score.
  - Create the game-over / victory screen with a "Play Again" option.
- **Screen Navigation (`Main.py`)**:
  - Connect `WecomePage.py`, `Graphics.py`, `Gamplay.py`, and `FinalPage.py` under a single `tk.Tk()` root window so clicking **"Save Bob."** launches the actual game instead of leaving a blank window.

---

## Project Structure

- `WecomePage.py` – Welcome screen UI, title animations, rules, and start/exit buttons.
- `Graphics.py` – Color theme variables and main gameplay window setup.
- `Gamplay.py` – Core Hangman rules, word bank, and 10-second turn timer.
- `Scoring.py` – Score and penalty tracking.
- `FinalPage.py` – Win/loss end screen.
- `Main.py` – Master controller connecting all screens.
- `display.py` – UI helper functions.
- `bob.png` – Character sprite asset.
- `test.py` – Testing sandbox.

---

## How to Run Current Build

1. Navigate to the project folder:
   ```bash
   cd explorations-starter-hangman/csc10FinalProject
   ```
2. Run the welcome screen:
   ```bash
   python WecomePage.py
   ```
*(Requires Python 3.x with `tkinter` installed.)*
