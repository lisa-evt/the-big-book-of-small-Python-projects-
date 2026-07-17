"""Module for generating ASCII art based on user-provided words.

The program allows the user to select an ASCII art template and fill 
its outline with cyclically repeating letters of a chosen word.
"""

from itertools import cycle
import sys


from assets.ASCII.arts import art_collection


def custom_word_art(template_art: str, word: str) -> str:
    """Replaces all symbols in a template with letters from the given word.

    Args:
        template_art: The source text template (ASCII art).
        word: The word to cyclically fill the outline with.

    Returns:
        The generated custom ASCII art as a string.
    """
    char_pool = cycle(word)
    result_lines = []

    for line in template_art.splitlines():
        new_line = [
            char if char.isspace() else next(char_pool) 
            for char in line
        ]
        result_lines.append("".join(new_line))

    return "\n".join(result_lines)


def display_menu(collection: dict[str, str]) -> None:
    """Prints a numbered list of available templates to the console."""
    print("Available art templates:")
    for index, name in enumerate(collection, start=1):
        print(f"{index}. {name}")


def get_user_choice(max_value: int) -> int:
    """Prompts the user for a template number and validates the input.

    Args:
        max_value: The maximum allowed number (total count of templates).

    Returns:
        The zero-based index of the selected item.

    Raises:
        ValueError: If the input is not a number or is out of range.
    """
    user_input = input(f"\nSelect an art number (1-{max_value}): ").strip()
    try:
        choice = int(user_input)
    except ValueError as err:
        raise ValueError("Error: Input must be a number.") from err

    if not 1 <= choice <= max_value:
        raise ValueError(
            f"Error: Please choose a number between 1 and {max_value}."
        )

    return choice - 1


def main() -> None:
    """Main entry point of the program."""
    if not art_collection:
        print("Error: The art collection is empty.")
        sys.exit(1)

    display_menu(art_collection)

    try:
        art_index = get_user_choice(len(art_collection))
    except ValueError as err:
        print(err)
        sys.exit(1)

    user_word = input("Enter a word to fill the art (e.g., hi): ").strip()
    if not user_word:
        print("Error: The word cannot be empty!")
        sys.exit(1)

    keys_list = list(art_collection.keys())
    chosen_key = keys_list[art_index]
    template = art_collection[chosen_key]

    print(f"\nYour '{chosen_key}' art made of '{user_word}':")
    final_art = custom_word_art(template, user_word)
    print(final_art)


if __name__ == "__main__":
    main()