from typing_extensions import List

from cards import Card

class Player:
    def __init__(self, money: int) -> None:
        self.money: int = money
        self.hole_cards: List[Card] = []

    def Player_turn(self) -> str:
        choice: str = input("What do you want to do (call, raise, fold): ")

        if choice == "call" or choice == "raise" or choice == "fold":
            return choice
        else:
            raise ValueError("invalid choice")
