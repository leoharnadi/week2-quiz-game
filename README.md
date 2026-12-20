# Korean Basics Quiz Game

A quiz game for basic Korean (TOPIK I level) that runs in the terminal.
It is written in Python and uses only the standard library.

Made for Mission 2 of the Kyungnam IT course.

## Overview

You answer multiple-choice questions about Korean grammar and vocabulary.
You can add, list and delete questions, use hints, and see your past scores.
Everything is saved to a file, so it is still there the next time you play.

![Menu](docs/screenshots/menu.png)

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
| 1. Play Quiz | Choose how many questions, then answer them in random order. |
| 2. Add Quiz | Add a question with 4 choices, the answer, and an optional hint. |
| 3. Quiz List | Show all questions, with the answer and hint. |
| 4. Check Score | Show your best score and your last 10 games. |
| 5. Delete Quiz | Pick a question by number and delete it (asks to confirm). |
| 6. Exit | Close the game. |

**Scoring**

- A correct answer is worth **1 point**.
- Type `0` to see a hint. A correct answer after a hint is worth **0.5 points**.
- A wrong answer is worth 0 points.
- Your best score is the most points in one game.

**Input checks**

- Spaces around your input are ignored (` 1 ` works).
- Letters, empty input, or numbers out of range show a message and ask again.
- Ctrl+C does not crash the game. It saves your data and exits.

**Saving**

- Your data is saved after every change.
- If `state.json` is missing, the game starts with the 10 default questions.
- If `state.json` is broken, the game shows a message, keeps a backup
  (`state.json.bak`), and restores the default questions.

### Bonus features

All 5 bonus challenges are done:

| Bonus | How it works |
|-------|--------------|
| Random order | Questions are shuffled every game. |
| Number of questions | You choose how many to play (1 to all). |
| Hints | Each question can have a hint. Using it gives 0.5 points instead of 1. |
| Delete quiz | Menu 5. The file is updated right away. |
| Score history | Every game is saved with date, questions, correct answers, hints and points. |

## File Structure

```
week2-quiz-game/
├── main.py          # Starts the game, handles Ctrl+C
├── quiz_game.py     # QuizGame class: menu, features, save/load
├── quiz.py          # Quiz class: one question
├── quiz_data.py     # The 10 default questions
├── input_utils.py   # Input checks used everywhere
├── state.json       # Saved data (created when you run the game)
├── docs/
│   └── screenshots/ # Images used in this README
├── README.md
└── .gitignore
```

## Data File (`state.json`)

- **Where:** the project root folder, next to `main.py`.
- **What it does:** stores your questions, best score and game history.
- **When:** created on the first run. Updated when you add or delete
  a question, finish a game, or exit.
- **Format:** JSON, UTF-8 (Korean text is saved as normal text).

```json
{
  "quizzes": [
    {
      "question": "Which subject marker completes 사과___ 맛있어요?",
      "choices": ["은", "를", "가", "에"],
      "answer": 3,
      "hint": "은/는 marks the topic. 이/가 marks the subject."
    }
  ],
  "best_score": 7.5,
  "score_history": [
    {
      "date": "2026-12-20 17:32",
      "questions": 10,
      "correct": 8,
      "hints": 1,
      "points": 7.5
    }
  ]
}
```

| Key | Type | Meaning |
|-----|------|---------|
| `quizzes` | list | All questions |
| `question` | text | The question |
| `choices` | list of 4 texts | The answer options |
| `answer` | number 1–4 | Which choice is correct |
| `hint` | text (optional) | Shown when the player types `0` |
| `best_score` | number, or `null` | Most points in one game. `null` means not played yet |
| `score_history` | list | One entry per finished game, oldest first |
| `date` | text | When the game was played |
| `questions` | number | How many questions were played |
| `correct` | number | How many answers were correct |
| `hints` | number | Correct answers that used a hint |
| `points` | number | Points for that game |

`state.json` is not uploaded to GitHub (it is in `.gitignore`),
because each player has their own data.

## Screenshots

**Play Quiz:** choose the number of questions, use a hint, see the result.

![Play Quiz](docs/screenshots/play_quiz.png)

**Add Quiz** (with a hint)

![Add Quiz](docs/screenshots/add_quiz.png)

**Quiz List**

![Quiz List](docs/screenshots/quiz_list.png)

**Check Score** (best score and recent games)

![Check Score](docs/screenshots/check_score.png)

**Delete Quiz**, then the list without the deleted question

![Delete Quiz](docs/screenshots/delete_quiz.png)

![Quiz List after delete](docs/screenshots/quiz_list_after_delete.png)

**Ctrl+C** exits safely and saves

![Ctrl+C exit](docs/screenshots/exit_interrupted.png)

## Development

**Environment:** VS Code, Python 3.12, Git

![Development environment](docs/screenshots/dev.png)

**Git history** (`git log --oneline --graph`): each feature was built on
its own branch and merged into `main`.

![Git log](docs/screenshots/gitlog.png)

The screenshot is one commit behind, because it was added in a commit.
For the live, up-to-date graph, see the
[GitHub network graph](https://github.com/leoharnadi/week2-quiz-game/network).
