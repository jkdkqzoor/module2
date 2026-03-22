from game.exceptions import GameOver, EnemyDown
from game.models import Enemy
from game.settings import (
    ATTACK_PAIRS_OUTCOME,
    POINTS_FOR_FIGHT,
    POINTS_FOR_KILLING,
    HARD_MODE_MULTIPLIER,
    SCORE_FILE
)
from game.score import ScoreHandler


class Game:
    def __init__(self, player, mode):
        self.player = player
        self.mode = mode
        self.enemy = self.create_enemy()

    def create_enemy(self):
        level = self.player.score + 1
        return Enemy(level, self.mode)

    def play(self):
        while True:
            result = self.fight()
            try:
                self.handle_fight_result(result)
                self.message(result)
            except EnemyDown:
                print("Enemy defeated!")
                self.player.add_score(POINTS_FOR_KILLING)
                self.enemy = self.create_enemy()
            except GameOver:
                print("Game over!")
                self.save_score()
                break

    def fight(self):
        player_attack = self.player.select_attack()
        enemy_attack = self.enemy.select_attack()

        print(f"Enemy chose: {enemy_attack}")

        return ATTACK_PAIRS_OUTCOME[(player_attack, enemy_attack)]

    def handle_fight_result(self, result):
        if result == 1:
            self.enemy.decrease_lives()
            self.player.add_score(POINTS_FOR_FIGHT)

        elif result == -1:
            self.player.decrease_lives()

    def message(self, result):
        if not result:
            print("Draw")
        elif result == 1:
            print("You win!")
        elif result == -1:
            print("You lose!")

    def save_score(self):
        score = self.player.score
        if self.mode == '2':
            score *= HARD_MODE_MULTIPLIER

        handler = ScoreHandler(SCORE_FILE)
        handler.save(self.player.name, self.mode, score)