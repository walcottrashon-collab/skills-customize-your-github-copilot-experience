# 📘 Assignment: Hangman Game

## 🎯 Objective

Build the classic Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Prepare the word and game-state variables needed to begin a new Hangman game.

#### Requirements
Completed program should:

- Randomly select a secret word from a predefined list.
- Initialize variables to track the guessed letters and the number of incorrect guesses remaining.
- Set a maximum number of incorrect guesses.

### 🛠️ Build the Guessing Loop

#### Description
Create the main game loop that accepts letter guesses and updates the player's progress.

#### Requirements
Completed program should:

- Accept a one-letter guess from the player.
- Show the current progress using underscores for unrevealed letters, such as `_ y t _ o n`.
- Track each incorrect guess and display the number of attempts remaining.
- Continue until the secret word is guessed or the player runs out of attempts.

### 🛠️ Display the Result

#### Description
Finish the game by giving the player clear feedback about whether they won or lost.

#### Requirements
Completed program should:

- Display a win message and the completed word when the player guesses every letter.
- Display a lose message and reveal the secret word when the player exhausts all attempts.
