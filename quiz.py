"""Quiz class: one multiple-choice question."""


class Quiz:
    """A single quiz with a question, 4 choices and the answer number (1-4)."""

    NUM_CHOICES = 4

    def __init__(self, question, choices, answer):
        if len(choices) != Quiz.NUM_CHOICES:
            raise ValueError(f"A quiz needs exactly {Quiz.NUM_CHOICES} choices.")
        if not 1 <= answer <= Quiz.NUM_CHOICES:
            raise ValueError(f"Answer must be a number from 1 to {Quiz.NUM_CHOICES}.")

        self.question = question
        self.choices = list(choices)
        self.answer = answer

    def display(self, number=None):
        """Print the question and its numbered choices.

        number is the quiz's position (for example "Q3."), shown if given.
        """
        prefix = f"Q{number}. " if number is not None else ""
        print(f"\n {prefix}{self.question}")
        for index, choice in enumerate(self.choices, start=1):
            print(f"   {index}) {choice}")

    def is_correct(self, choice):
        """Return True if choice (1-4) is the right answer."""
        return choice == self.answer

    def correct_choice(self):
        """Return the text of the correct choice."""
        return self.choices[self.answer - 1]
