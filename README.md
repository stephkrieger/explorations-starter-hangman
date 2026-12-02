## Project Status

### What Currently Works
- **Welcome Screen (`WecomePage.py`)**:
  - **Fullscreen Window Setup**: Launches a fullscreen window (`Esc` key exits fullscreen mode).
  - **Typewriter & Drip Animation**: Types out `"Hangman"` letter-by-letter on a `tk.Canvas` and spawns animated blood drips at ~30 FPS.
  - **Rules Display**: Renders the 4 custom game rules in the bottom-left corner.
  - **Interactive Start & Exit Buttons**:
    - **Exit Button**: Closes the application cleanly (`root.destroy`) and includes hover color effects.
    - **Save Bob Button**: Plays a drip animation on click, disables the button, and destroys the welcome frame after 1.2 seconds to transition out.
  - **Image Loading**: Loads `bob.png` into memory via `tk.PhotoImage`.
- **Core Gameplay Loop (`Gamplay.py`)**:
  - **Playable Frame (`create_gameplay`)**: Renders the `"Save Bob."` title, masked secret word display (`_ _ _ _`), wrong guess counter (`0/5`), text entry box, and `"Guess"` button (with `Enter` key binding).
  - **Input Validation & State Tracking**: Validates single alphabetical characters, prevents duplicate guesses, and updates the masked word and attempt counter in real time.
  - **Win/Loss Detection**: Triggers victory (`"You saved Bob!"`) and game-over (`"The word was..."`) popup alerts via `tkinter.messagebox`.
 - **Scoring & End Screen (`Scoring.py`, `FinalPage.py`)**:
  - Track remaining attempts/time and calculate final score.
  - Create the game-over / victory screen with a "Play Again" option.

### What Needs to Be Coded / Fixed
- **Welcome Screen Image Placement (`WecomePage.py`)**:
  - Add `.place()` or `.pack()` to `art_label` inside `extra_art()` so Bob's image is visible on screen.
  - Update `tk.PhotoImage(file="bob.png")` to use the `img_path` variable already defined above it so it works from any directory.
- **Core Gameplay Upgrades (`Gamplay.py`)**:
  - Replace the hardcoded `"Smith"` secret word in `CreateSecretWord()` with random selection from a word bank.
  - Implement the **10-second countdown timer** per turn that penalizes the player if time runs out.
  - Replace the `tk.Entry` text input with the on-screen A–Z keyboard and connect win/loss states to `FinalPage.py` instead of `messagebox` popups.
- **Main Game Screen (`Graphics.py`)**:
  - Fix indentation errors inside `create_window_graphics()`.
  - Remove copied welcome-screen calls (`animate_text`, `show_rules`, `extra_art`) and integrate the gameplay UI.
  - Build the **on-screen A–Z keyboard** using your defined palette (`keyboard_background`, `key_color`, `correct_guess_key`) and add the fade-out effect for correct guesses.
  - Add **Bob's punishment/hangman stage area** (`bob_background` — note: add `#` to `"#432C16"`).
- **Screen Navigation (`Main.py`)**:
  - Connect `WecomePage.py`, `Gamplay.py`, `Graphics.py`, and `FinalPage.py` under a single `tk.Tk()` root window so clicking **"Save Bob."** launches the gameplay frame instead of leaving a blank window.

---

## Project Structure

- `WecomePage.py` – Welcome screen UI, title animations, rules, and start/exit buttons.
- `Gamplay.py` – Core Hangman rules, guess validation, win/loss detection, and gameplay UI prototype.
- `Graphics.py` – Color theme variables and main gameplay window styling.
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
