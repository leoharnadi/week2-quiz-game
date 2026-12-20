"""Shared input helpers that apply the common input rules (Step 3)."""


def ask_number(prompt, minimum, maximum):
    """Ask until the user enters a whole number from minimum to maximum.

    Leading and trailing spaces are ignored. Empty input, non-numbers and
    out-of-range numbers show a message and ask again.

    KeyboardInterrupt (Ctrl+C) and EOFError (input stream closed) are not
    caught here: they propagate to the caller, which exits safely.
    """
    while True:
        raw = input(prompt).strip()

        if raw == "":
            print(f" Input is empty. Enter a number from {minimum} to {maximum}.")
            continue

        try:
            number = int(raw)
        except ValueError:
            print(f" Invalid input. Enter a number from {minimum} to {maximum}.")
            continue

        if not minimum <= number <= maximum:
            print(f" Out of range. Enter a number from {minimum} to {maximum}.")
            continue

        return number


def ask_yes_no(prompt):
    """Ask until the user enters y or n (any case). Return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print(" Please enter y or n.")


def ask_optional_text(prompt):
    """Ask for text that may be skipped. Return the stripped text, or None if empty."""
    text = input(prompt).strip()
    return text or None


def ask_text(prompt):
    """Ask until the user enters non-empty text, and return it stripped."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print(" Input is empty. Please type something.")
