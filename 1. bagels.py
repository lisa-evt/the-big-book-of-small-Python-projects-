"""Bagels — a deductive logic game.

Refactored version implementing clean code principles, DRY, 
and comprehensive type hinting. Original game by Al Sweigart.
"""

from random import sample


# Game configuration constants
NUM_DIGITS: int = 3
MAX_GUESSES: int = 20
DIGITS_POOL: str = '0123456789'

WELCOME_MESSAGE: str = (
    f"Bagels, a deductive logic game.\n"
    f"I am thinking of a {NUM_DIGITS}-digit number with no repeated digits.\n\n"
    f"Try to guess what it is. Here are some clues:\n\n"
    f"When I say:     That means:\n"
    f"  Pico          One digit is correct but in the wrong position.\n"
    f"  Fermi         One digit is correct and in the right position.\n"
    f"  Bagels        No digit is correct.\n\n"
    f"For example, if the secret number was 248 and your guess was 843,\n"
    f"the clues would be: Fermi Pico."
)


def get_secret_num(digits_pool: str = DIGITS_POOL, length: int = NUM_DIGITS) -> str:
    """Generates a string of unique digits of a specified length.

    Args:
        digits_pool: A string containing characters to choose from.
        length: The length of the secret number to generate.

    Returns:
        A string of unique digits.
    """
    return ''.join(sample(digits_pool, length))


def get_clues(guess: str, secret_num: str) -> str:
    """Generates Pico, Fermi, or Bagels clues for the user's guess.

    Args:
        guess: The player's guessed number as a string.
        secret_num: The actual secret number as a string.

    Returns:
        A space-separated string of sorted clues, or 'Bagels'.
    """
    if guess == secret_num:
        return 'You got it!'

    clues: list[str] = []

    for i, char in enumerate(guess):
        if char == secret_num[i]:
            clues.append('Fermi')
        elif char in secret_num:
            clues.append('Pico')

    if not clues:
        return 'Bagels'

    # Sorting clues keeps the game challenging by not revealing which digit is which
    clues.sort()
    return ' '.join(clues)


def get_validated_guess(length: int = NUM_DIGITS) -> str:
    """Prompts the user for a guess and validates its format.

    Args:
        length: The required number of digits.

    Returns:
        A validated decimal string of the specified length.
    """
    while True:
        guess = input('> ').strip()
        if len(guess) == length and guess.isdecimal():
            return guess
        print(f'Error! Please enter exactly a {length}-digit number.')


def play_single_game(secret_num: str, max_guesses: int = MAX_GUESSES) -> bool:
    """Runs a single round of the game.

    Args:
        secret_num: The secret number the player needs to guess.
        max_guesses: Maximum number of attempts allowed.

    Returns:
        True if the player wins, False if they run out of guesses.
    """
    print(f'\nI have thought up a number.')
    print(f'You have {max_guesses} guesses to get it.\n')

    for attempt in range(1, max_guesses + 1):
        print(f'Guess #{attempt}')
        guess = get_validated_guess()
        clues = get_clues(guess, secret_num)
        print(clues)

        if guess == secret_num:
            return True

    print(f'\nYou ran out of guesses.\nThe answer was {secret_num}.')
    return False


def main() -> None:
    """Initializes and controls the main game loop."""
    print(WELCOME_MESSAGE)

    while True:
        secret_num = get_secret_num()
        play_single_game(secret_num)

        print('Do you want to play again? (yes or no)')
        play_again = input('> ').strip().lower()
        if not play_again.startswith('y'):
            break

    print('Thanks for playing!')


if __name__ == '__main__':
    main()
