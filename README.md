# Rock–Paper–Scissors (OOP Console Game)

## 📌 Description

This is a console-based Rock–Paper–Scissors game implemented using Object-Oriented Programming principles.
The player selects a move by entering a number (1, 2, or 3), while the opponent makes a random choice.

The game continues while the player has lives. Points are awarded based on the selected difficulty when the player wins. When the player loses all lives, the final score is saved to a file.

## 🎮 Game Rules

* 1 — Rock
* 2 — Scissors
* 3 — Paper
* Opponent selects randomly
* Rock beats Scissors
* Scissors beats Paper
* Paper beats Rock

## 📁 Project Structure

* `main.py` — entry point (menu and game запуск)
* `tests.py` — tests for classes and logic
* `game/` — main package:

  * `__init__.py` — package initializer
  * `models.py` — Player and Enemy classes
  * `settings.py` — constants and configuration
  * `exceptions.py` — custom exceptions
  * `game.py` — main game logic
  * `score.py` — score saving logic

## 🚀 How to Run

```bash
python main.py
```

## 🧪 Run Tests

```bash
python -m unittest tests.py
```

## 💾 Results

Final scores are saved to:

```
scores.txt
```

## 📌 Purpose

This project demonstrates:

* OOP principles (classes, encapsulation)
* Modular project structure
* Exception handling
* File I/O operations
