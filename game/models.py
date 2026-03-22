import random
from game.settings import PLAYER_LIVES, ALLOWED_ATTACKS
from game.exceptions import GameOver, EnemyDown


class Player:
    def __init__(self, name):
        self.name = name
        self.lives = PLAYER_LIVES
        self.score = 0

    def select_attack(self):
        while True:
            attack = input('Enter attack (1-Paper, 2-Stone, 3-Scissors): ')
            if attack in ALLOWED_ATTACKS:
                return ALLOWED_ATTACKS[attack]
            else:
                print("Only allowed attacks are 1, 2 or 3")

    def decrease_lives(self):
        self.lives -= 1
        if self.lives <= 0:
            raise GameOver()

    def add_score(self, points):
        self.score += points


class Enemy:
    def __init__(self, level, mode):
        self.level = level
        multiplier = 1 if mode == '1' else 2
        self.lives = PLAYER_LIVES * level * multiplier

    @staticmethod
    def select_attack():
        return random.choice(list(ALLOWED_ATTACKS.values()))

    def decrease_lives(self):
        self.lives -= 1
        if self.lives <= 0:
            raise EnemyDown()