"""Korean Basics Quiz Game - entry point."""

from input_utils import ask_number

LINE = "=" * 40

MENU_OPTIONS = [
    "Play Quiz",
    "Add Quiz",
    "Quiz List",
    "Check Score",
    "Exit",
]
EXIT_CHOICE = len(MENU_OPTIONS)


def print_menu():
    """Print the main menu."""
    print()
    print(LINE)
    print(" Korean Basics Quiz Game (TOPIK I)")
    print(LINE)
    for number, label in enumerate(MENU_OPTIONS, start=1):
        print(f" {number}. {label}")
    print(LINE)


def run_menu():
    """Show the menu and run the chosen feature until the user exits."""
    while True:
        print_menu()
        choice = ask_number(" Choose: ", 1, len(MENU_OPTIONS))

        if choice == 1:
            print(" [Play Quiz] Coming soon.")
        elif choice == 2:
            print(" [Add Quiz] Coming soon.")
        elif choice == 3:
            print(" [Quiz List] Coming soon.")
        elif choice == 4:
            print(" [Check Score] Coming soon.")
        elif choice == EXIT_CHOICE:
            print(" Goodbye! 안녕히 가세요!")
            break


def main():
    """Run the game and exit safely on Ctrl+C or end of input."""
    try:
        run_menu()
    except KeyboardInterrupt:
        print("\n Interrupted (Ctrl+C). Exiting safely.")
    except EOFError:
        print("\n Input ended. Exiting safely.")


if __name__ == "__main__":
    main()
