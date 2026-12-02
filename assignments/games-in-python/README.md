# 📘 Assignment: Games in Python - Hangman Game

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Hangman Game

#### Description
Prepare the secret word and game variables before the player starts guessing.

#### Requirements
Completed program should:

- Randomly select a secret word from a predefined list
- Initialize variables to track the guessed letters
- Track the number of incorrect guesses
- Set a maximum number of incorrect guesses


### 🛠️ Build the Guessing Loop

#### Description
Create the main game loop that accepts guesses and updates the player's progress.

#### Requirements
Completed program should:

- Accept a one-letter guess from the player
- Ignore or prompt again for guesses that are not one letter
- Show current progress with underscores for unrevealed letters, such as `_ y t _ o n`
- Track incorrect guesses and display the number of attempts remaining
- Continue until the secret word is guessed or the player runs out of attempts


### 🛠️ Display the Result

#### Description
Finish the game by giving the player clear feedback about the outcome.

#### Requirements
Completed program should:

- Display a win message and the completed word when every letter is guessed
- Display a lose message and reveal the secret word when all attempts are used
