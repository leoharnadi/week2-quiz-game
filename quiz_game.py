"""QuizGame class: manages the quizzes, the best score and the menu."""

import json
import math
import os
import random
from datetime import datetime
from pathlib import Path

from input_utils import ask_number, ask_optional_text, ask_text, ask_yes_no
from quiz import Quiz
from quiz_data import get_default_quizzes

LINE = "=" * 40
HINT_POINTS = 0.5  # points for a correct answer after using a hint (normal: 1)
HISTORY_SHOWN = 10  # number of recent games shown in Check Score
STATE_FILE = Path(__file__).parent / "state.json"


class QuizGame:
    """The whole quiz game: quiz list, best score, menu and file storage."""

    def __init__(self, state_file=STATE_FILE):
        self.state_file = state_file
        self.quizzes = []
        self.best_score = None  # most points in one game, None until first play
        self.score_history = []  # one dict per finished game, oldest first
        self.is_loaded = False  # True once load_state() has finished
        self.menu = [
            ("Play Quiz", self.play_quiz),
            ("Add Quiz", self.add_quiz),
            ("Quiz List", self.show_quiz_list),
            ("Check Score", self.show_score),
            ("Delete Quiz", self.delete_quiz),
            ("Exit", None),
        ]

    # ---------- Menu ----------

    def run(self):
        """Load the saved state, then run the menu until the user exits."""
        self.load_state()
        while True:
            self.show_menu()
            choice = ask_number(" Choose: ", 1, len(self.menu))
            _, action = self.menu[choice - 1]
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
        """Ask the chosen number of quizzes in random order, then show the result.

        A correct answer is worth 1 point, or HINT_POINTS if a hint was used.
        The best score is updated if the new score is higher.
        """
        print("\n [Play Quiz]")
        if not self.quizzes:
            print(" There are no quizzes yet. Add one from the menu first.")
            return

        count = self.ask_question_count()

        # Shuffle a copy, so the saved order of self.quizzes does not change.
        questions = self.quizzes[:]
        random.shuffle(questions)
        questions = questions[:count]

        correct = 0
        hinted = 0  # correct answers given after using a hint
        for number, quiz in enumerate(questions, start=1):
            quiz.display(number)
            choice, used_hint = self.ask_answer(quiz)
            if quiz.is_correct(choice):
                correct += 1
                if used_hint:
                    hinted += 1
                    print(f" Correct! 정답! (hint used: {format_points(HINT_POINTS)} points)")
                else:
                    print(" Correct! 정답!")
            else:
                print(f" Wrong. The answer was {quiz.answer}) {quiz.correct_choice()}")

        points = correct - hinted * (1 - HINT_POINTS)
        if points.is_integer():
            points = int(points)  # save 8, not 8.0
        self.print_result(correct, len(questions), hinted, points)
        self.record_game(len(questions), correct, hinted, points)
        self.update_best_score(points)
        self.save_state()

    def ask_answer(self, quiz):
        """Ask for an answer. If the quiz has a hint, 0 shows it first.

        Returns (choice, used_hint).
        """
        if not quiz.hint:
            choice = ask_number(
                f" Your answer (1-{Quiz.NUM_CHOICES}): ", 1, Quiz.NUM_CHOICES
            )
            return choice, False

        choice = ask_number(
            f" Your answer (1-{Quiz.NUM_CHOICES}, 0 = hint): ", 0, Quiz.NUM_CHOICES
        )
        if choice != 0:
            return choice, False

        print(f" Hint: {quiz.hint}")
        choice = ask_number(
            f" Your answer (1-{Quiz.NUM_CHOICES}): ", 1, Quiz.NUM_CHOICES
        )
        return choice, True

    def ask_question_count(self):
        """Ask how many questions to play. Skip the question if there is only 1."""
        total = len(self.quizzes)
        if total == 1:
            return 1
        return ask_number(f" How many questions? (1-{total}): ", 1, total)

    def print_result(self, correct, total, hinted, points):
        """Print the number of correct answers, hints used and points."""
        percent = round(correct / total * 100)
        print()
        print(LINE)
        print(f" Result: {correct} / {total} correct ({percent}%)")
        if hinted:
            print(f" Hints used on correct answers: {hinted}")
        print(f" Points: {format_points(points)}")
        print(LINE)

    def record_game(self, questions, correct, hints, points):
        """Add one finished game to the score history."""
        self.score_history.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "questions": questions,
            "correct": correct,
            "hints": hints,
            "points": points,
        })

    def update_best_score(self, score):
        """Set score (points in one game) as the best score if it is higher."""
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            print(f" New best score: {format_points(score)} points!")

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
        hint = ask_optional_text(" Hint (press Enter to skip): ")

        self.quizzes.append(Quiz(question, choices, answer, hint))
        print(f" Quiz added. There are now {len(self.quizzes)} quizzes.")
        if not self.save_state():
            print(" (The quiz is kept for this session only.)")

    def show_quiz_list(self):
        """Print every saved quiz with its correct answer marked."""
        print("\n [Quiz List]")
        if not self.quizzes:
            print(" There are no quizzes yet. Add one from the menu first.")
            return

        print(f" Total: {len(self.quizzes)} quizzes")
        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number, show_answer=True)

    def delete_quiz(self):
        """Ask which quiz to delete, confirm, then remove it and save the file."""
        print("\n [Delete Quiz]")
        if not self.quizzes:
            print(" There are no quizzes to delete.")
            return

        for number, quiz in enumerate(self.quizzes, start=1):
            print(f" {number}. {quiz.question}")
        total = len(self.quizzes)
        number = ask_number(f" Number to delete (1-{total}, 0 = cancel): ", 0, total)
        if number == 0:
            print(" Cancelled.")
            return

        quiz = self.quizzes[number - 1]
        quiz.display(number, show_answer=True)
        if not ask_yes_no(" Delete this quiz? (y/n): "):
            print(" Cancelled.")
            return

        self.quizzes.pop(number - 1)
        print(f" Quiz deleted. There are now {len(self.quizzes)} quizzes.")
        if not self.save_state():
            print(" (The change is kept for this session only.)")

    def show_score(self):
        """Print the best score and the most recent games, newest first."""
        print("\n [Check Score]")
        if self.best_score is None:
            print(" No quiz has been played yet. Play one from the menu first.")
            return

        print(f" Best score: {format_points(self.best_score)} points in one game")
        if not self.score_history:
            return

        recent = self.score_history[-HISTORY_SHOWN:][::-1]  # last N, newest first
        print(f"\n Recent games ({len(recent)} of {len(self.score_history)}):")
        print(f" {'Date':<16}  {'Questions':>9}  {'Correct':>7}  {'Hints':>5}  {'Points':>6}")
        for game in recent:
            print(
                f" {game['date']:<16}  {game['questions']:>9}  {game['correct']:>7}"
                f"  {game['hints']:>5}  {format_points(game['points']):>6}"
            )

    # ---------- File storage ----------

    def load_state(self):
        """Load the quizzes and best score from the state file.

        Missing file: start with the default quizzes.
        Broken file (invalid JSON, wrong structure, bad values, read error):
        show a message, back it up, and restore the default quizzes.
        """
        if not self.state_file.exists():
            print(" No save file found. Starting with the default quizzes.")
            self.reset_to_defaults()
            self.save_state()
            return

        try:
            with open(self.state_file, "r", encoding="utf-8") as file:
                data = json.load(file)
            quizzes, best_score, score_history = self.parse_state(data)
        except (OSError, ValueError, KeyError, TypeError) as error:
            # json.JSONDecodeError and UnicodeDecodeError are subclasses of ValueError.
            reason = f"missing key {error}" if isinstance(error, KeyError) else error
            print(f" Could not read {self.state_file.name}: {reason}")
            print(" Restoring the default quizzes.")
            self.backup_broken_file()
            self.reset_to_defaults()
            self.save_state()
            return

        self.quizzes = quizzes
        self.best_score = best_score
        self.score_history = score_history
        self.is_loaded = True

    @staticmethod
    def parse_state(data):
        """Check the loaded JSON data and return (quizzes, best_score, score_history).

        "best_score" and "score_history" may be missing (older save files).

        Raises ValueError, KeyError or TypeError if the data is not valid.
        """
        if not isinstance(data, dict):
            raise ValueError("the top level must be a JSON object")
        if not isinstance(data["quizzes"], list):
            raise ValueError('"quizzes" must be a list')
        quizzes = [Quiz.from_dict(item) for item in data["quizzes"]]

        best_score = data.get("best_score")
        if best_score is not None:
            check_number(best_score, "best_score")

        score_history = data.get("score_history", [])
        if not isinstance(score_history, list):
            raise ValueError('"score_history" must be a list')
        for game in score_history:
            if not isinstance(game, dict):
                raise ValueError('every "score_history" entry must be an object')
            if not isinstance(game["date"], str):
                raise ValueError('"date" in "score_history" must be text')
            for key in ("questions", "correct", "hints"):
                check_number(game[key], key, whole=True)
            check_number(game["points"], "points")
        return quizzes, best_score, score_history

    def reset_to_defaults(self):
        """Replace the current state with the default quizzes and no scores."""
        self.quizzes = get_default_quizzes()
        self.best_score = None
        self.score_history = []
        self.is_loaded = True

    def backup_broken_file(self):
        """Rename a broken state file to *.bak so its contents are not lost."""
        backup = self.state_file.with_name(self.state_file.name + ".bak")
        try:
            os.replace(self.state_file, backup)
            print(f" The broken file was saved as {backup.name}.")
        except OSError:
            pass  # Not critical: the file is overwritten by the next save.

    def save_state(self):
        """Save the quizzes and the best score to the state file (UTF-8).

        Writes to a temporary file first, then replaces the real file in one
        step, so a crash during writing never leaves a half-written file.
        Returns True on success, False if the file could not be written.
        """
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
            "score_history": self.score_history,
        }
        temp_file = self.state_file.with_name(self.state_file.name + ".tmp")
        try:
            with open(temp_file, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
            os.replace(temp_file, self.state_file)
        except OSError as error:
            print(f" Could not save {self.state_file.name}: {error}")
            return False
        return True

    def save_on_exit(self):
        """Save before an unexpected exit (Ctrl+C or end of input).

        Skipped if loading never finished, so an empty game never
        overwrites the saved file.
        """
        if self.is_loaded and self.save_state():
            print(" Your data has been saved.")


def format_points(points):
    """Format points without a trailing .0 (8 -> "8", 7.5 -> "7.5")."""
    return f"{points:g}"


def check_number(value, name, whole=False):
    """Raise ValueError unless value is a number from 0 up (a whole number if whole).

    bool is rejected because it is a subclass of int (True would count as 1).
    NaN and Infinity are rejected because Python's json accepts them.
    """
    allowed = int if whole else (int, float)
    kind = "a whole number" if whole else "a number"
    if isinstance(value, bool) or not isinstance(value, allowed):
        raise ValueError(f'"{name}" must be {kind}')
    if not math.isfinite(value) or value < 0:
        raise ValueError(f'"{name}" must be {kind} from 0 up')
