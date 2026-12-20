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
            hint="은/는 marks the topic. 이/가 marks the subject.",
        ),
        Quiz(
            "Which correctly means \"I am a student\"?",
            ["저는 학생이에요.", "저는 학생예요.", "저는 학생이예요.", "저는 학생을이에요."],
            1,
            hint="이에요 comes after a consonant, 예요 after a vowel. 학생 ends in ㅇ.",
        ),
        Quiz(
            "\"I study at the library.\" Complete: 도서관___ 공부해요.",
            ["에", "에서", "에게", "를"],
            2,
            hint="에 marks a destination or a time. 에서 marks where an action happens.",
        ),
        Quiz(
            "What is the correct polite future form of 가다?",
            ["갈을 거예요", "가을 거예요", "가를 거예요", "갈 거예요"],
            4,
            hint="After a vowel stem, add ㄹ 거예요. After a consonant stem, add 을 거예요.",
        ),
        Quiz(
            "What is the correct polite past form of 먹다?",
            ["먹았어요", "먹였어요", "먹었어요", "먹겠어요"],
            3,
            hint="If the last stem vowel is ㅏ or ㅗ, add 았어요. Otherwise, add 었어요.",
        ),
        Quiz(
            "How do you say \"on Monday night\"?",
            ["월요일에 밤", "월요일 밤에", "월요일 밤에서", "월요일을 밤에"],
            2,
            hint="The time particle 에 is used once, at the end of the whole time phrase.",
        ),
        Quiz(
            "Complete \"The weather will be hot tomorrow\": 내일 날씨가 ___.",
            ["더울 거예요", "덥을 거예요", "더올 거예요", "더워 거예요"],
            1,
            hint="덥다 is ㅂ-irregular: ㅂ changes to 우 before a vowel.",
        ),
        Quiz(
            "What is the correct polite future form of 듣다 (\"to listen\")?",
            ["듣을 거예요", "들 거예요", "들어 거예요", "들을 거예요"],
            4,
            hint="듣다 is ㄷ-irregular: ㄷ changes to ㄹ before a vowel.",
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
            hint="Look at the vowels: 시 + 어 → ?",
        ),
        Quiz(
            "Which correctly means \"three books\"?",
            ["책 삼 개", "책 셋 권", "책 세 권", "책 세 명"],
            3,
            hint="Books use the counter 권, with native Korean numbers (셋 → 세 before a counter).",
        ),
    ]
