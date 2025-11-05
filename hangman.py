#!/usr/bin/env python3
"""
Simple Hangman Game
A fun word-guessing game for friends!
"""

import random
import os
import sys


# ASCII art for hangman stages
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    -------
    """
]

# Word list for the game
WORD_LIST = [
    "python", "javascript", "programming", "computer", "algorithm",
    "function", "variable", "database", "network", "software",
    "keyboard", "monitor", "internet", "website", "developer",
    "debugging", "compiler", "framework", "library", "coding",
    "terminal", "command", "interface", "application", "system",
    "memory", "processor", "graphics", "security", "encryption",
    "adventure", "mountain", "ocean", "sunshine", "rainbow",
    "guitar", "piano", "music", "dancing", "painting",
    "chocolate", "pizza", "coffee", "restaurant", "kitchen"
]


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def display_game_state(word, guessed_letters, wrong_guesses):
    """Display the current game state"""
    clear_screen()
    print("\n" + "="*50)
    print("           HANGMAN GAME")
    print("="*50 + "\n")

    # Display hangman
    print(HANGMAN_STAGES[len(wrong_guesses)])

    # Display word with guessed letters
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord: " + display_word)
    print(f"\nWrong guesses remaining: {6 - len(wrong_guesses)}")

    if guessed_letters:
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

    if wrong_guesses:
        print(f"Wrong guesses: {', '.join(sorted(wrong_guesses))}")

    print("\n" + "-"*50)


def get_guess(guessed_letters, wrong_guesses):
    """Get a valid guess from the player"""
    all_guessed = guessed_letters.union(wrong_guesses)

    while True:
        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1:
            print("Please enter a single letter!")
            continue

        if not guess.isalpha():
            print("Please enter a valid letter!")
            continue

        if guess in all_guessed:
            print(f"You already guessed '{guess}'! Try another letter.")
            continue

        return guess


def play_game(word=None):
    """Main game logic"""
    if word is None:
        word = random.choice(WORD_LIST).lower()
    else:
        word = word.lower()

    guessed_letters = set()
    wrong_guesses = set()
    max_wrong = 6

    while True:
        display_game_state(word, guessed_letters, wrong_guesses)

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("\n🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(f"The word was: {word.upper()}")
            return True

        # Check lose condition
        if len(wrong_guesses) >= max_wrong:
            print(HANGMAN_STAGES[-1])
            print("\n💀 GAME OVER! 💀")
            print(f"The word was: {word.upper()}")
            return False

        # Get player guess
        guess = get_guess(guessed_letters, wrong_guesses)

        if guess in word:
            guessed_letters.add(guess)
            print(f"\n✓ Correct! '{guess}' is in the word!")
        else:
            wrong_guesses.add(guess)
            print(f"\n✗ Wrong! '{guess}' is not in the word.")

        input("\nPress Enter to continue...")


def main():
    """Main program loop"""
    clear_screen()
    print("\n" + "="*50)
    print("       WELCOME TO HANGMAN!")
    print("="*50)
    print("\nGuess the word one letter at a time.")
    print("You have 6 wrong guesses before the game is over!")
    print("\n" + "="*50)

    games_won = 0
    games_played = 0

    while True:
        print("\n\nGame Mode:")
        print("1. Random word")
        print("2. Enter custom word (for friends to guess)")
        print("3. Quit")

        choice = input("\nSelect option (1-3): ").strip()

        if choice == "1":
            games_played += 1
            if play_game():
                games_won += 1

        elif choice == "2":
            clear_screen()
            print("\n" + "="*50)
            print("Player 1: Enter a word for your friend to guess")
            print("="*50)
            print("\n(Make sure they're not looking at the screen!)\n")

            custom_word = input("Enter word: ").strip()

            if not custom_word.isalpha():
                print("Invalid word! Please use only letters.")
                input("\nPress Enter to continue...")
                continue

            clear_screen()
            print("\n" + "="*50)
            print("Word has been set!")
            print("="*50)
            print(f"\nThe word has {len(custom_word)} letters.")
            input("\nPlayer 2: Press Enter when ready to start guessing...")

            games_played += 1
            if play_game(custom_word):
                games_won += 1

        elif choice == "3":
            clear_screen()
            print("\n" + "="*50)
            print("         THANKS FOR PLAYING!")
            print("="*50)
            if games_played > 0:
                print(f"\nGames played: {games_played}")
                print(f"Games won: {games_won}")
                print(f"Win rate: {games_won/games_played*100:.1f}%")
            print("\n" + "="*50 + "\n")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
        sys.exit(0)
