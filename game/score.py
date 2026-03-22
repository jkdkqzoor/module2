from game.settings import MAX_RECORDS_NUMBER


class PlayerRecord:
    def __init__(self, name, mode, score):
        self.name = name
        self.mode = mode
        self.score = int(score)

    def __gt__(self, other):
        return self.score > other.score

    def __eq__(self, other):
        return self.name == other.name and self.mode == other.mode

    def __str__(self):
        return f"{self.name} {self.mode} {self.score}"


class GameRecord:
    def __init__(self):
        self.records = []

    def add_record(self, new_record):
        for i, record in enumerate(self.records):
            if record == new_record:
                if new_record.score > record.score:
                    self.records[i] = new_record
                return
        self.records.append(new_record)

    def prepare_records(self):
        self.records.sort(reverse=True)
        self.records = self.records[:MAX_RECORDS_NUMBER]


class ScoreHandler:
    def __init__(self, file_name):
        self.file_name = file_name
        self.game_record = GameRecord()
        self.read()

    def read(self):
        try:
            with open(self.file_name, 'r') as file:
                for line in file:
                    name, mode, score = line.strip().split()
                    record = PlayerRecord(name, mode, score)
                    self.game_record.add_record(record)
        except FileNotFoundError:
            pass

    def save(self, name, mode, score):
        record = PlayerRecord(name, mode, score)
        self.game_record.add_record(record)
        self.game_record.prepare_records()

        with open(self.file_name, 'w') as file:
            for r in self.game_record.records:
                file.write(str(r) + '\n')

    def display(self):
        print("\n=== SCORE TABLE ===")
        for r in self.game_record.records:
            print(f"{r.name} | {r.mode} | {r.score}")