from player import Player
from cards import Card
import random

class Bot(Player):
    def __init__(self, name: str, money: int) -> None:
        super().__init__(name, money)
        self.hole_cards: list[Card] = []

    def turn(self) -> tuple[str, int]:
        choice = random.randint(1, 3)
        if choice == 1:
            return ("call", 0)
        elif choice == 2 and self.money > 0:
            amount = random.randint(1, self.money // 2)
            return ("raise", amount)
        else:
            return ("fold", 0)
