"""
Что нужно протестировать:

Player:

    Создание игрока с корректным именем и начальными значениями (lives, score)
    Метод add_score корректно увеличивает очки
    Метод decrease_lives уменьшает жизни на 1
    Метод decrease_lives вызывает GameOver, когда жизни заканчиваются

Enemy:

    Создание соперника с корректным количеством жизней в зависимости от уровня и сложности
    Метод select_attack возвращает одно из допустимых значений
    Метод decrease_lives вызывает EnemyDown, когда жизни заканчиваются

Game:

    Метод fight возвращает корректный результат (-1, 0, 1) для разных комбинаций атак
    Метод create_enemy создаёт соперника с правильным уровнем

PlayerRecord:

    Метод __gt__ корректно сравнивает записи по очкам
    Метод __eq__ корректно сравнивает записи по имени и режиму

GameRecord:

    Метод add_record добавляет новую запись
    Метод add_record перезаписывает существующую запись при совпадении имени и режима
    Метод prepare_records сортирует записи по убыванию очков и обрезает до MAX_RECORDS_NUMBER

ScoreHandler:

    Метод read корректно читает файл и создаёт объекты PlayerRecord
    Метод save корректно записывает данные в файл

    Подсказка: для тестирования методов, которые используют input(), можно использовать unittest.mock.patch
"""


import unittest
from unittest.mock import patch, mock_open

from game.models import Player, Enemy
from game.game import Game
from game.score import PlayerRecord, GameRecord, ScoreHandler
from game.exceptions import GameOver, EnemyDown
from game.settings import PLAYER_LIVES, ALLOWED_ATTACKS


class TestPlayer(unittest.TestCase):

    def test_player_creation(self):
        player = Player("August")
        self.assertEqual(player.name, "August")
        self.assertEqual(player.lives, PLAYER_LIVES)
        self.assertEqual(player.score, 0)

    def test_add_score(self):
        player = Player("August")
        player.add_score(5)
        self.assertEqual(player.score, 5)

    def test_decrease_lives(self):
        player = Player("August")
        player.decrease_lives()
        self.assertEqual(player.lives, PLAYER_LIVES - 1)

    def test_decrease_lives_game_over(self):
        player = Player("August")
        player.lives = 1
        with self.assertRaises(GameOver):
            player.decrease_lives()


class TestEnemy(unittest.TestCase):

    def test_enemy_creation_normal(self):
        enemy = Enemy(level=2, mode='1')
        self.assertEqual(enemy.lives, PLAYER_LIVES * 2)

    def test_enemy_creation_hard(self):
        enemy = Enemy(level=2, mode='2')
        self.assertEqual(enemy.lives, PLAYER_LIVES * 2 * 2)

    def test_select_attack(self):
        attack = Enemy.select_attack()
        self.assertIn(attack, ALLOWED_ATTACKS.values())

    def test_decrease_lives_enemy_down(self):
        enemy = Enemy(level=1, mode='1')
        enemy.lives = 1
        with self.assertRaises(EnemyDown):
            enemy.decrease_lives()


class TestGame(unittest.TestCase):

    def setUp(self):
        self.player = Player("August")
        self.game = Game(self.player, mode='1')

    @patch('game.models.Enemy.select_attack')
    @patch('game.models.Player.select_attack')
    def test_fight_win(self, mock_player, mock_enemy):
        mock_player.return_value = 'Paper'
        mock_enemy.return_value = 'Stone'
        result = self.game.fight()
        self.assertEqual(result, 1)

    @patch('game.models.Enemy.select_attack')
    @patch('game.models.Player.select_attack')
    def test_fight_draw(self, mock_player, mock_enemy):
        mock_player.return_value = 'Paper'
        mock_enemy.return_value = 'Paper'
        result = self.game.fight()
        self.assertEqual(result, 0)

    @patch('game.models.Enemy.select_attack')
    @patch('game.models.Player.select_attack')
    def test_fight_lose(self, mock_player, mock_enemy):
        mock_player.return_value = 'Paper'
        mock_enemy.return_value = 'Scissors'
        result = self.game.fight()
        self.assertEqual(result, -1)

    def test_create_enemy_level(self):
        self.player.score = 3
        enemy = self.game.create_enemy()
        self.assertEqual(enemy.level, 4)


class TestPlayerRecord(unittest.TestCase):

    def test_gt(self):
        r1 = PlayerRecord("A", "1", 10)
        r2 = PlayerRecord("B", "1", 5)
        self.assertTrue(r1 > r2)

    def test_eq(self):
        r1 = PlayerRecord("A", "1", 10)
        r2 = PlayerRecord("A", "1", 20)
        self.assertEqual(r1, r2)


class TestGameRecord(unittest.TestCase):

    def test_add_record_new(self):
        gr = GameRecord()
        r = PlayerRecord("A", "1", 10)
        gr.add_record(r)
        self.assertIn(r, gr.records)

    def test_add_record_replace(self):
        gr = GameRecord()
        r1 = PlayerRecord("A", "1", 10)
        r2 = PlayerRecord("A", "1", 20)
        gr.add_record(r1)
        gr.add_record(r2)
        self.assertEqual(gr.records[0].score, 20)

    def test_prepare_records(self):
        gr = GameRecord()
        for i in range(10):
            gr.add_record(PlayerRecord(f"A{i}", "1", i))
        gr.prepare_records()
        self.assertTrue(len(gr.records) <= 5)
        self.assertTrue(all(gr.records[i].score >= gr.records[i+1].score
                            for i in range(len(gr.records)-1)))


class TestScoreHandler(unittest.TestCase):

    @patch("builtins.open", new_callable=mock_open,
           read_data="John 1 10\nJane 2 20\n")
    def test_read(self, mock_file):
        handler = ScoreHandler("fake.txt")
        self.assertEqual(len(handler.game_record.records), 2)

    @patch("builtins.open", new_callable=mock_open)
    def test_save(self, mock_file):
        handler = ScoreHandler("fake.txt")
        handler.save("John", "1", 10)

        mock_file.assert_called_with("fake.txt", "w")
        handle = mock_file()
        self.assertTrue(handle.write.called)


if __name__ == "__main__":
    unittest.main()