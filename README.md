# Hangman Game

## Overview

Hangman Game is a simple command-line Python game where players try to guess a hidden word one letter at a time. The game reveals one or two letters at the start to make gameplay more engaging and beginner-friendly.

This project was developed as part of the CodeAlpha Internship Program.

## Features

* Random word selection
* 45+ built-in words
* One or two letters revealed at the start
* Tracks guessed letters
* Limits incorrect guesses
* Play multiple rounds
* Simple command-line interface

## Technologies Used

* Python 3
* Random Module

## How to Play

1. The game selects a random word.
2. One or two letters are revealed automatically.
3. Enter one letter at a time.
4. Correct guesses reveal letters in the word.
5. Incorrect guesses reduce your remaining attempts.
6. Guess the entire word before running out of attempts.

## Project Structure

```text
hangman-game/
│
├── hangman.py
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/sohankumargoud/codealpha-task1.git
```

### Navigate to the Project Folder

```bash
cd codealpha-task1
```

### Run the Program

```bash
python hangman.py
```

## Example Gameplay

```text
Welcome to Hangman!

Word: _ _ _ _ _ _
Guessed letters: a
Incorrect guesses left: 6

Enter a letter: p

Good guess!
```

## Learning Concepts

* Python Loops
* Conditional Statements
* Lists
* String Manipulation
* Random Module
* User Input Handling

## Future Enhancements

* Difficulty Levels
* Score Tracking
* Categories for Words
* ASCII Hangman Graphics
* Multiplayer Mode

## Author

Sohan Kumar Goud

GitHub: https://github.com/sohankumargoud

## Internship

CodeAlpha Internship Program
