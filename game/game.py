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
    """
    Core game logic controller.

    Manages the game loop, player-enemy interactions,
    combat resolution, and score handling.
    """

    def __init__(self, player, mode):
        """
        Initialize a new game instance.

        Args:
            player: The player object participating in the game.
            mode (str): Game difficulty mode.
        """
        self.player = player
        self.mode = mode
        self.enemy = self.create_enemy()

    def create_enemy(self):
        """
        Create a new enemy based on the player's current score.

        Returns:
            Enemy: A new enemy instance with level scaled to player progress.
        """
        level = self.player.score + 1
        return Enemy(level, self.mode)

    def play(self):
        """
        Start and run the main game loop.

        Continues until a GameOver exception is raised.
        Handles fight results, enemy defeat, and game termination.
        """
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
        """
        Execute a single fight round.

        Retrieves attacks from both player and enemy,
        then determines the outcome.

        Returns:
            int: Fight result:
                1  -> player wins
                0  -> draw
               -1  -> player loses
        """
        player_attack = self.player.select_attack()
        enemy_attack = self.enemy.select_attack()

        print(f"Enemy chose: {enemy_attack}")

        return ATTACK_PAIRS_OUTCOME[(player_attack, enemy_attack)]

    def handle_fight_result(self, result):
        """
        Apply the effects of a fight result.

        Args:
            result (int): Outcome of the fight.
        """
        if result == 1:
            self.enemy.decrease_lives()
            self.player.add_score(POINTS_FOR_FIGHT)

        elif result == -1:
            self.player.decrease_lives()

    @staticmethod
    def message(result):
        """
        Display the result of the fight to the player.

        Args:
            result (int): Outcome of the fight.
        """
        if not result:
            print("Draw")
        elif result == 1:
            print("You win!")
        elif result == -1:
            print("You lose!")

    def save_score(self):
        """
        Save the player's score to a file.

        Applies a multiplier if hard mode is selected.
        """
        score = self.player.score
        if self.mode == '2':
            score *= HARD_MODE_MULTIPLIER

        handler = ScoreHandler(SCORE_FILE)
        handler.save(self.player.name, self.mode, score)