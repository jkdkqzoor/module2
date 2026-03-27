class GameOver(Exception):
    """
    Exception raised when the game is over.

    This exception is typically used to signal that the player
    has lost or the game session has ended.
    """
    pass


class EnemyDown(Exception):
    """
    Exception raised when an enemy is defeated.

    This exception can be used to indicate that the player
    has successfully eliminated an enemy.
    """
    pass