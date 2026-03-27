from game.models import Player
from game.game import Game
from game.settings import MODES, SCORE_FILE
from game.score import ScoreHandler


def create_player():
    """
    Create a new player and select game mode.

    Prompts the user to enter a name and choose a valid game mode.

    Returns:
        tuple: (Player, str) where:
            - Player: created player instance
            - str: selected game mode
    """
    name = input("Enter your name: ")

    while True:
        mode = input("Choose mode: 1-Normal, 2-Hard: ")
        if mode in MODES:
            return Player(name), mode


def play_game():
    """
    Initialize and start a new game session.
    """
    player, mode = create_player()
    game = Game(player, mode)
    game.play()


def show_scores():
    """
    Display saved player scores.
    """
    handler = ScoreHandler(SCORE_FILE)
    handler.display()


def exit_game():
    """
    Exit the game application.
    """
    print("Goodbye!")
    exit()


def main():
    """
    Entry point of the application.

    Displays the main menu and handles user input
    for navigating between game options.
    """
    while True:
        print("\n1. Play")
        print("2. Show scores")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == '1':
            play_game()
        elif choice == '2':
            show_scores()
        elif choice == '3':
            exit_game()


if __name__ == "__main__":
    main()