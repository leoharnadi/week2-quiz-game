"""Default quiz data: Korean Basics (TOPIK I level)."""

from quiz import Quiz


def get_default_quizzes():
    """Return a new list of the default quizzes.

    A new list is built on every call, so changes made during the game
    never modify the defaults used to restore a missing or broken file.
    """
    return [
        Quiz(
            "Which subject marker completes 사과___ 맛있어요?",
            ["은", "를", "가", "에"],
            3,
        ),
        Quiz(
            "Which correctly means \"I am a student\"?",
            ["저는 학생이에요.", "저는 학생예요.", "저는 학생이예요.", "저는 학생을이에요."],
            1,
        ),
        Quiz(
            "\"I study at the library.\" Complete: 도서관___ 공부해요.",
            ["에", "에서", "에게", "를"],
            2,
        ),
        Quiz(
            "What is the correct polite future form of 가다?",
            ["갈을 거예요", "가을 거예요", "가를 거예요", "갈 거예요"],
            4,
        ),
        Quiz(
            "What is the correct polite past form of 먹다?",
            ["먹았어요", "먹였어요", "먹었어요", "먹겠어요"],
            3,
        ),
        Quiz(
            "How do you say \"on Monday night\"?",
            ["월요일에 밤", "월요일 밤에", "월요일 밤에서", "월요일을 밤에"],
            2,
        ),
        Quiz(
            "Complete \"The weather will be hot tomorrow\": 내일 날씨가 ___.",
            ["더울 거예요", "덥을 거예요", "더올 거예요", "더워 거예요"],
            1,
        ),
        Quiz(
            "What is the correct polite future form of 듣다 (\"to listen\")?",
            ["듣을 거예요", "들 거예요", "들어 거예요", "들을 거예요"],
            4,
        ),
        Quiz(
            "Why does 마시다 become 마셔요?",
            [
                "ㅅ changes to ㅆ.",
                "ㅣ + ㅓ contracts to ㅕ.",
                "Every verb ending in 다 takes 셔요.",
                "ㅣ disappears without combining with another vowel.",
            ],
            2,
        ),
        Quiz(
            "Which correctly means \"three books\"?",
            ["책 삼 개", "책 셋 권", "책 세 권", "책 세 명"],
            3,
        ),
    ]
