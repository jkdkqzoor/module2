import random
from game.settings import PLAYER_LIVES, ALLOWED_ATTACKS
from game.exceptions import GameOver, EnemyDown


class Player:
    """
    Represents the player in the game.

    Handles player state such as lives and score,
    and provides methods for actions like attacking.
    """

    def __init__(self, name):
        """
        Initialize a new player.

        Args:
            name (str): Player's name.
        """
        self.name = name
        self.lives = PLAYER_LIVES
        self.score = 0

    @staticmethod
    def select_attack():
        """
        Prompt the player to choose an attack.

        Repeats until a valid input is provided.

        Returns:
            str: Selected attack.

        Raises:
            ValueError: If input is invalid (handled internally).
        """
        while True:
            attack = input('Enter attack (1-Paper, 2-Stone, 3-Scissors): ')
            if attack in ALLOWED_ATTACKS:
                return ALLOWED_ATTACKS[attack]
            else:
                print("Only allowed attacks are 1, 2 or 3")

    def decrease_lives(self):
        """
        Decrease player's lives by one.

        Raises:
            GameOver: If player's lives reach zero.
        """
        self.lives -= 1
        if self.lives <= 0:
            raise GameOver()

    def add_score(self, points):
        """
        Increase player's score.

        Args:
            points (int): Number of points to add.
        """
        self.score += points


class Enemy:
    """
    Represents an enemy in the game.

    Enemy difficulty scales with player progress and game mode.
    """

    def __init__(self, level, mode):
        """
        Initialize a new enemy.

        Args:
            level (int): Enemy level (affects difficulty).
            mode (str): Game mode ('1' for normal, '2' for hard).
        """
        self.level = level
        multiplier = 1 if mode == '1' else 2
        self.lives = PLAYER_LIVES * level * multiplier

    @staticmethod
    def select_attack():
        """
        Randomly select an attack.

        Returns:
            str: Selected attack.
        """
        return random.choice(list(ALLOWED_ATTACKS.values()))

    def decrease_lives(self):
        """
        Decrease enemy's lives by one.

        Raises:
            EnemyDown: If enemy's lives reach zero.
        """
        self.lives -= 1
        if self.lives <= 0:
            raise EnemyDown()