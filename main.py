"""Korean Basics Quiz Game - entry point."""

import json
from pathlib import Path

from input_utils import ask_number, ask_text
from quiz import Quiz
from quiz_data import get_default_quizzes

LINE = "=" * 40
STATE_FILE = Path(__file__).parent / "state.json"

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


def print_result(correct, total):
    """Print the number of correct answers and the score as a percentage."""
    percent = round(correct / total * 100)
    print()
    print(LINE)
    print(f" Result: {correct} / {total} correct ({percent}%)")
    print(LINE)


def play_quiz(quizzes):
    """Ask every quiz in order and return the number of correct answers.

    Returns None if there are no quizzes to play.
    """
    print("\n [Play Quiz]")
    if not quizzes:
        print(" There are no quizzes yet. Add one from the menu first.")
        return None

    correct = 0
    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number)
        choice = ask_number(
            f" Your answer (1-{Quiz.NUM_CHOICES}): ", 1, Quiz.NUM_CHOICES
        )
        if quiz.is_correct(choice):
            print(" Correct! 정답!")
            correct += 1
        else:
            print(f" Wrong. The answer was {quiz.answer}) {quiz.correct_choice()}")

    print_result(correct, len(quizzes))
    return correct


def add_quiz(quizzes):
    """Ask for a new quiz, add it to the list and save the file."""
    print("\n [Add Quiz]")
    question = ask_text(" Question: ")
    choices = [
        ask_text(f" Choice {number}: ")
        for number in range(1, Quiz.NUM_CHOICES + 1)
    ]
    answer = ask_number(
        f" Answer number (1-{Quiz.NUM_CHOICES}): ", 1, Quiz.NUM_CHOICES
    )

    quizzes.append(Quiz(question, choices, answer))
    save_state(quizzes)
    print(f" Quiz added. There are now {len(quizzes)} quizzes.")


def show_quiz_list(quizzes):
    """Print every saved quiz with its correct answer marked."""
    print("\n [Quiz List]")
    if not quizzes:
        print(" There are no quizzes yet. Add one from the menu first.")
        return

    print(f" Total: {len(quizzes)} quizzes")
    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number, show_answer=True)


def save_state(quizzes):
    """Save the quizzes to state.json (UTF-8)."""
    data = {"quizzes": [quiz.to_dict() for quiz in quizzes]}
    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_quizzes():
    """Load the quizzes from state.json, or use the defaults if it is missing."""
    if not STATE_FILE.exists():
        return get_default_quizzes()
    with open(STATE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    return [Quiz.from_dict(item) for item in data["quizzes"]]


def run_menu(quizzes):
    """Show the menu and run the chosen feature until the user exits."""
    while True:
        print_menu()
        choice = ask_number(" Choose: ", 1, len(MENU_OPTIONS))

        if choice == 1:
            play_quiz(quizzes)
        elif choice == 2:
            add_quiz(quizzes)
        elif choice == 3:
            show_quiz_list(quizzes)
        elif choice == 4:
            print(" [Check Score] Coming soon.")
        elif choice == EXIT_CHOICE:
            print(" Goodbye! 안녕히 가세요!")
            break


def main():
    """Run the game and exit safely on Ctrl+C or end of input."""
    quizzes = load_quizzes()
    try:
        run_menu(quizzes)
    except KeyboardInterrupt:
        print("\n Interrupted (Ctrl+C). Exiting safely.")
    except EOFError:
        print("\n Input ended. Exiting safely.")


if __name__ == "__main__":
    main()
