"""QuizGame class: manages the quizzes, the best score and the menu."""

import json
from pathlib import Path

from input_utils import ask_number, ask_text
from quiz import Quiz
from quiz_data import get_default_quizzes

LINE = "=" * 40
STATE_FILE = Path(__file__).parent / "state.json"


class QuizGame:
    """The whole quiz game: quiz list, best score, menu and file storage."""

    def __init__(self, state_file=STATE_FILE):
        self.state_file = state_file
        self.quizzes = []
        self.best_score = None  # percentage (0-100), None until first play
        self.menu = [
            ("Play Quiz", self.play_quiz),
            ("Add Quiz", self.add_quiz),
            ("Quiz List", self.show_quiz_list),
            ("Check Score", self.show_score),
            ("Exit", None),
        ]

    # ---------- Menu ----------

    def run(self):
        """Load the saved state, then run the menu until the user exits."""
        self.load_state()
        while True:
            self.show_menu()
            choice = ask_number(" Choose: ", 1, len(self.menu))
            label, action = self.menu[choice - 1]
            if action is None:
                print(" Goodbye! 안녕히 가세요!")
                break
            action()

    def show_menu(self):
        """Print the main menu."""
        print()
        print(LINE)
        print(" Korean Basics Quiz Game (TOPIK I)")
        print(LINE)
        for number, (label, _) in enumerate(self.menu, start=1):
            print(f" {number}. {label}")
        print(LINE)

    # ---------- Features ----------

    def play_quiz(self):
        """Ask every quiz in order, show the result and update the best score."""
        print("\n [Play Quiz]")
        if not self.quizzes:
            print(" There are no quizzes yet. Add one from the menu first.")
            return

        correct = 0
        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number)
            choice = ask_number(
                f" Your answer (1-{Quiz.NUM_CHOICES}): ", 1, Quiz.NUM_CHOICES
            )
            if quiz.is_correct(choice):
                print(" Correct! 정답!")
                correct += 1
            else:
                print(f" Wrong. The answer was {quiz.answer}) {quiz.correct_choice()}")

        total = len(self.quizzes)
        percent = round(correct / total * 100)
        self.print_result(correct, total, percent)
        self.update_best_score(percent)

    def print_result(self, correct, total, percent):
        """Print the number of correct answers and the score as a percentage."""
        print()
        print(LINE)
        print(f" Result: {correct} / {total} correct ({percent}%)")
        print(LINE)

    def update_best_score(self, score):
        """Save score as the best score if it is higher than the current one."""
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            self.save_state()
            print(f" New best score: {score}%!")

    def add_quiz(self):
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

        self.quizzes.append(Quiz(question, choices, answer))
        self.save_state()
        print(f" Quiz added. There are now {len(self.quizzes)} quizzes.")

    def show_quiz_list(self):
        """Print every saved quiz with its correct answer marked."""
        print("\n [Quiz List]")
        if not self.quizzes:
            print(" There are no quizzes yet. Add one from the menu first.")
            return

        print(f" Total: {len(self.quizzes)} quizzes")
        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number, show_answer=True)

    def show_score(self):
        """Print the best score, or a message if no quiz has been played yet."""
        print("\n [Check Score]")
        if self.best_score is None:
            print(" No quiz has been played yet. Play one from the menu first.")
        else:
            print(f" Best score: {self.best_score}%")

    # ---------- File storage ----------

    def load_state(self):
        """Load the quizzes and best score from the state file.

        If the file is missing, use the default quizzes and no best score.
        """
        if not self.state_file.exists():
            self.quizzes = get_default_quizzes()
            self.best_score = None
            return
        with open(self.state_file, "r", encoding="utf-8") as file:
            data = json.load(file)
        self.quizzes = [Quiz.from_dict(item) for item in data["quizzes"]]
        self.best_score = data.get("best_score")

    def save_state(self):
        """Save the quizzes and the best score to the state file (UTF-8)."""
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
        }
        with open(self.state_file, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
