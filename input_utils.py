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
