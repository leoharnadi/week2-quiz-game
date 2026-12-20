"""Korean Basics Quiz Game - entry point."""

LINE = "=" * 40

MENU_OPTIONS = [
    "Play Quiz",
    "Add Quiz",
    "Quiz List",
    "Check Score",
    "Exit",
]


def print_menu():
    """Print the main menu."""
    print()
    print(LINE)
    print(" Korean Basics Quiz Game (TOPIK I)")
    print(LINE)
    for number, label in enumerate(MENU_OPTIONS, start=1):
        print(f" {number}. {label}")
    print(LINE)


def main():
    """Show the menu and run the chosen feature until the user exits."""
    while True:
        print_menu()
        choice = input(" Choose: ").strip()

        if choice == "1":
            print(" [Play Quiz] Coming soon.")
        elif choice == "2":
            print(" [Add Quiz] Coming soon.")
        elif choice == "3":
            print(" [Quiz List] Coming soon.")
        elif choice == "4":
            print(" [Check Score] Coming soon.")
        elif choice == "5":
            print(" Goodbye! 안녕히 가세요!")
            break
        else:
            print(f" Invalid input. Enter a number from 1 to {len(MENU_OPTIONS)}.")


if __name__ == "__main__":
    main()
