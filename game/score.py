from game.settings import MAX_RECORDS_NUMBER


class PlayerRecord:
    """
    Represents a single player's score record.

    Stores player's name, game mode, and score.
    Supports comparison and string representation.
    """

    def __init__(self, name, mode, score):
        """
        Initialize a player record.

        Args:
            name (str): Player's name.
            mode (str): Game mode.
            score (int | str): Player's score.
        """
        self.name = name
        self.mode = mode
        self.score = int(score)

    def __gt__(self, other):
        """
        Compare records by score.

        Args:
            other (PlayerRecord): Another record to compare with.

        Returns:
            bool: True if this record has a higher score.
        """
        return self.score > other.score

    def __eq__(self, other):
        """
        Check if two records belong to the same player and mode.

        Args:
            other (PlayerRecord): Another record.

        Returns:
            bool: True if name and mode are equal.
        """
        return self.name == other.name and self.mode == other.mode

    def __str__(self):
        """
        Convert record to string format for saving.

        Returns:
            str: String representation of the record.
        """
        return f"{self.name} {self.mode} {self.score}"


class GameRecord:
    """
    Stores and manages multiple player records.

    Ensures unique records per player and mode,
    and keeps only top results.
    """

    def __init__(self):
        """Initialize an empty record list."""
        self.records = []

    def add_record(self, new_record):
        """
        Add or update a player record.

        If a record with the same player and mode exists,
        it updates the score only if the new one is higher.

        Args:
            new_record (PlayerRecord): Record to add.
        """
        for i, record in enumerate(self.records):
            if record == new_record:
                if new_record.score > record.score:
                    self.records[i] = new_record
                return
        self.records.append(new_record)

    def prepare_records(self):
        """
        Sort and limit records.

        Keeps only top records based on score,
        limited by MAX_RECORDS_NUMBER.
        """
        self.records.sort(reverse=True)
        self.records = self.records[:MAX_RECORDS_NUMBER]


class ScoreHandler:
    """
    Handles reading, saving, and displaying game scores.

    Works with a file to persist player records.
    """

    def __init__(self, file_name):
        """
        Initialize score handler and load existing records.

        Args:
            file_name (str): Path to the score file.
        """
        self.file_name = file_name
        self.game_record = GameRecord()
        self.read()

    def read(self):
        """
        Read records from a file.

        Ignores the file if it does not exist.
        """
        try:
            with open(self.file_name, 'r') as file:
                for line in file:
                    name, mode, score = line.strip().split()
                    record = PlayerRecord(name, mode, score)
                    self.game_record.add_record(record)
        except FileNotFoundError:
            pass

    def save(self, name, mode, score):
        """
        Save a new score and update the file.

        Args:
            name (str): Player's name.
            mode (str): Game mode.
            score (int): Player's score.
        """
        record = PlayerRecord(name, mode, score)
        self.game_record.add_record(record)
        self.game_record.prepare_records()

        with open(self.file_name, 'w') as file:
            for r in self.game_record.records:
                file.write(str(r) + '\n')

    def display(self):
        """
        Display the score table in the console.
        """
        print("\n=== SCORE TABLE ===")
        for r in self.game_record.records:
            print(f"{r.name} | {r.mode} | {r.score}")