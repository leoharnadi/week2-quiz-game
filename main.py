"""Korean Basics Quiz Game - entry point."""

from quiz_game import QuizGame


def main():
    """Run the game and exit safely on Ctrl+C or end of input."""
    game = QuizGame()
    try:
        game.run()
    except KeyboardInterrupt:
        print("\n Interrupted (Ctrl+C). Exiting safely.")
    except EOFError:
        print("\n Input ended. Exiting safely.")


if __name__ == "__main__":
    main()
