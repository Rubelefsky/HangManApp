# HangManApp

A fun, interactive Hangman game you can play with friends!

## Features

- Classic hangman gameplay with ASCII art
- Two game modes:
  - **Random Word Mode**: Play against the computer with random words
  - **Custom Word Mode**: Take turns with friends - one person enters a word, the other guesses
- Track your statistics (games played, won, win rate)
- Colorful interface with visual hangman progression
- Built-in word list with 45+ words

## How to Play

### Starting the Game

```bash
python3 hangman.py
```

### Game Rules

1. The game will display blank spaces representing the letters in the word
2. Guess one letter at a time
3. If the letter is in the word, it will be revealed
4. If the letter is not in the word, you lose one life
5. You have 6 wrong guesses before losing the game
6. Win by guessing all letters before running out of lives!

### Playing with Friends

**Option 1: Random Word Mode**
- Select option 1 from the menu
- Take turns guessing letters
- Work together or compete to see who can win with fewer wrong guesses

**Option 2: Custom Word Mode**
- Select option 2 from the menu
- Player 1 enters a secret word (Player 2 looks away!)
- Player 2 tries to guess the word
- Take turns being the word setter and guesser

## Requirements

- Python 3.6 or higher
- No additional packages required (uses only standard library)

## Tips

- Start with common letters like E, A, O, T, N
- Look for common word patterns
- Vowels are your friends!
- Keep track of which letters you've already guessed

Enjoy the game!
