"""Quiz class: one multiple-choice question."""


class Quiz:
    """A single quiz: a question, NUM_CHOICES choices and the answer number.

    The answer is 1-based: a number from 1 to NUM_CHOICES.
    """

    NUM_CHOICES = 4

    def __init__(self, question, choices, answer):
        # Type checks matter for data loaded from state.json, which may be edited by hand.
        if not isinstance(question, str) or not question.strip():
            raise ValueError("Question must be non-empty text.")
        if not isinstance(choices, (list, tuple)) or len(choices) != Quiz.NUM_CHOICES:
            raise ValueError(f"A quiz needs exactly {Quiz.NUM_CHOICES} choices.")
        if not all(isinstance(choice, str) and choice.strip() for choice in choices):
            raise ValueError("Every choice must be non-empty text.")
        # bool is a subclass of int in Python, so True would otherwise count as 1.
        if isinstance(answer, bool) or not isinstance(answer, int):
            raise ValueError("Answer must be a whole number.")
        if not 1 <= answer <= Quiz.NUM_CHOICES:
            raise ValueError(f"Answer must be a number from 1 to {Quiz.NUM_CHOICES}.")

        self.question = question
        self.choices = list(choices)
        self.answer = answer

    def display(self, number=None, show_answer=False):
        """Print the question and its numbered choices.

        number is the quiz's position (for example "Q3."), shown if given.
        If show_answer is True, the correct choice is marked.
        """
        prefix = f"Q{number}. " if number is not None else ""
        print(f"\n {prefix}{self.question}")
        for index, choice in enumerate(self.choices, start=1):
            marker = "  <- answer" if show_answer and index == self.answer else ""
            print(f"   {index}) {choice}{marker}")

    def is_correct(self, choice):
        """Return True if choice (1 to NUM_CHOICES) is the right answer."""
        return choice == self.answer

    def correct_choice(self):
        """Return the text of the correct choice."""
        return self.choices[self.answer - 1]

    def to_dict(self):
        """Return the quiz as a dict that can be saved as JSON."""
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Quiz from a dict loaded from JSON."""
        return cls(data["question"], data["choices"], data["answer"])
