# Korean Basics Quiz Game

A quiz game for basic Korean (TOPIK I level) that runs in the terminal.
It is written in Python and uses only the standard library.

Made for Mission 2 of the Kyungnam IT course.

## Overview

You answer multiple-choice questions about Korean grammar and vocabulary.
You can also add your own questions. Your questions and your best score
are saved to a file, so they are still there the next time you play.

## Quiz Topic

**Korean Basics (TOPIK I).**

We are learning TOPIK I in our Korean course right now. The grammar is fresh
in my memory, and making the questions helped me review it. The quiz covers:

- Particles (이/가, 에/에서)
- 이에요 / 예요
- Past and future tense (-었어요, -(으)ㄹ 거예요)
- Irregular verbs (ㅂ, ㄷ)
- Vowel contraction (마시다 → 마셔요)
- Counters (책 세 권)

## How to Run

You need **Python 3.10 or higher**.

```bash
git clone https://github.com/leoharnadi/week2-quiz-game.git
cd week2-quiz-game
python3 main.py
```

On Windows, use `python main.py`.

## Features

| Menu | What it does |
|------|--------------|
| 1. Play Quiz | Answer every question. Shows if each answer is right, then your score. |
| 2. Add Quiz | Add a question with 4 choices and the correct answer. |
| 3. Quiz List | Show all questions, with the correct answer marked. |
| 4. Check Score | Show your best score. |
| 5. Exit | Save and close the game. |

**Input checks**

- Spaces around your input are ignored (` 1 ` works).
- Letters, empty input, or numbers out of range show a message and ask again.
- Ctrl+C does not crash the game. It saves your data and exits.

**Saving**

- If `state.json` is missing, the game starts with the 10 default questions.
- If `state.json` is broken, the game shows a message, keeps a backup
  (`state.json.bak`), and restores the default questions.

## File Structure

```
week2-quiz-game/
├── main.py          # Starts the game, handles Ctrl+C
├── quiz_game.py     # QuizGame class: menu, features, save/load
├── quiz.py          # Quiz class: one question
├── quiz_data.py     # The 10 default questions
├── input_utils.py   # Input checks used everywhere
├── state.json       # Saved data (created when you run the game)
├── README.md
└── .gitignore
```

## Data File (`state.json`)

- **Where:** the project root folder, next to `main.py`.
- **What it does:** stores your questions and your best score.
- **When:** created on the first run. Updated when you add a question,
  get a new best score, or exit.
- **Format:** JSON, UTF-8 (Korean text is saved as normal text).

```json
{
  "quizzes": [
    {
      "question": "Which subject marker completes 사과___ 맛있어요?",
      "choices": ["은", "를", "가", "에"],
      "answer": 3
    }
  ],
  "best_score": 8
}
```

| Key | Type | Meaning |
|-----|------|---------|
| `quizzes` | list | All questions |
| `question` | text | The question |
| `choices` | list of 4 texts | The answer options |
| `answer` | number 1–4 | Which choice is correct |
| `best_score` | number, or `null` | Most correct answers in one game. `null` means not played yet |

`state.json` is not uploaded to GitHub (it is in `.gitignore`),
because each player has their own data.
