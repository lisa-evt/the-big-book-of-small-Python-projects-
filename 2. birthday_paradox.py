"""Birthday Paradox Simulation — refactored version.
Original by Al Sweigart, refactored for readability and performance.
"""
import calendar
import datetime
import random
from collections import Counter
from textwrap import dedent


NUM_SIMULATIONS = 100_000
START_OF_YEAR = datetime.date(2001, 1, 1)
DAYS_IN_YEAR = 365


def get_birthdays(number_of_birthdays):
    """Returns list of random birthdays"""
    return [
        START_OF_YEAR + datetime.timedelta(random.randint(0, DAYS_IN_YEAR - 1))
        for _ in range(number_of_birthdays)
    ]


def get_repeating_birthdays(birthdays):
    """Return dict {data: count} for repeating dates"""
    counts = Counter(birthdays)
    return {date: count for date, count in counts.items() if count > 1}


def format_date(date):
    """Formates data into 'Jul 15'."""
    return f"{calendar.month_abbr[date.month]} {date.day}"


def get_valid_group_size(max_size=100):
    """Asks and validates user's number of dates to generate"""
    while True:
        response = input(f"How many birthdays shall I generate? (Max {max_size})\n> ")
        if response.isdecimal() and 0 < int(response) <= max_size:
            return int(response)


def print_intro():
    print(dedent("""\
        Birthday Paradox, by Al Sweigart al@inventwithpython.com

        The birthday paradox shows us that in a group of N people, the odds
        that two of them have matching birthdays is surprisingly large.
        This program does a Monte Carlo simulation (that is, repeated random
        simulations) to explore this concept.
        (It's not actually a paradox, it's just a surprising result."""))


def print_birthdays(birthdays):
    dates_str = ', '.join(format_date(date) for date in birthdays)
    print(dedent(f"""\
        Here are {len(birthdays)} birthdays:
        {dates_str}
        """))


def print_repeats(repeats):
    print('In this simulation, ', end='')
    if not repeats:
        print('there are no matching birthdays.')
        return
    for date, count in repeats.items():
        print(f'{count} people have a birthday on {format_date(date)}.')
    print()


def run_simulations(group_size, num_simulations=NUM_SIMULATIONS):
    """Запускает num_simulations симуляций и возвращает,
    в скольких из них было хотя бы одно совпадение."""
    sim_match_count = 0
    for i in range(num_simulations):
        if i % 10_000 == 0:
            print(i, 'simulations run...')
        birthdays = get_birthdays(group_size)
        if get_repeating_birthdays(birthdays):
            sim_match_count += 1
    return sim_match_count


def main():

    print_intro()
    group_size = get_valid_group_size()
    print()

    birthdays = get_birthdays(group_size)
    print_birthdays(birthdays)

    repeats = get_repeating_birthdays(birthdays)
    print_repeats(repeats)

    input(dedent(f"""\
        Generating {group_size} random birthdays {NUM_SIMULATIONS:,} times...
        Press Enter to begin..."""))

    sim_match_count = run_simulations(group_size)
    print(f'{NUM_SIMULATIONS:,} simulations run.')

    probability = round(sim_match_count / NUM_SIMULATIONS * 100, 2)


    print(dedent(f"""\
        Out of {NUM_SIMULATIONS:,} simulations of {group_size} people, a
        matching birthday in that group was {sim_match_count} times. This means
        that {group_size} people have a {probability}% chance of
        having a matching birthday in their group.
        That's probably more than you would think!"""))


if __name__ == '__main__':
    main()