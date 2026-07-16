"""Bagels — refactored version.
Original by Al Sweigart, refactored for readability and performance.
"""
from random import sample

NUM_DIGITS = 3
MAX_GUESSES = 20
NUMBERS = '0123456789'


def get_secret_num():
    """Returns NUM_DIGITS str with unique digits"""
    secret_num = sample(NUMBERS, NUM_DIGITS)
    return ''.join(secret_num)


def get_clues(guess, secret_num):
    if guess == secret_num:
        return 'You got it!'

    clues = []
    remaining = set(secret_num)
    fermi_indices = set()

    for i, guess_char in enumerate(guess):
        if guess_char == secret_num[i]:
            clues.append('Fermi')
            remaining.discard(guess_char)
            fermi_indices.add(i)

    for i, guess_char in enumerate(guess):
        if i in fermi_indices:
            continue
        if guess_char in remaining:
            clues.append('Pico')
            remaining.discard(guess_char)

    if not clues:
        return 'Bagels'

    clues.sort()
    return ' '.join(clues)


def users_input_validator():
    while True:
        guess = input('> ')
        if len(guess) == NUM_DIGITS and guess.isdecimal():
            return guess
        print(f'Error! Please enter exactly a {NUM_DIGITS}-digit number.')


def one_play_through(secret_num):
    num_guesses = 1

    while num_guesses <= MAX_GUESSES:
        print(f'Guess #{num_guesses}')
        guess = users_input_validator()
        clues = get_clues(guess, secret_num)
        print(clues)
        
        if guess == secret_num:
            return True
            
        num_guesses += 1

    # Этот код сработает, только если цикл while завершился (попытки кончились)
    print(f'You ran out of guesses.\nThe answer was {secret_num}.')
    return False


def main():
    print(
        f'Bagels, a deductive logic game.\n'
        f'I am thinking of a {NUM_DIGITS}-digit number with no repeated digits.\n\n'
        f'Try to guess what it is. Here are some clues:\n\n'
        f'When I say:     That means:\n'
        f'Pico            One digit is correct but in the wrong position.\n'
        f'Fermi           One digit is correct and in the right position.\n'
        f'Bagels          No digit is correct.\n\n'
        f'For example, if the secret number was 248 and your guess was 843,\n'
        f'the clues would be Fermi Pico.'
    )

    while True:
        secret_num = get_secret_num()

        print(f'\nI have thought up a number.')
        print(f'You have {MAX_GUESSES} guesses to get it.\n')

        one_play_through(secret_num)

        print('Do you want to play again? (yes or no)')
        if not input('> ').lower().startswith('y'):
            break
            
    print('Thanks for playing!')


if __name__ == '__main__':
    main()