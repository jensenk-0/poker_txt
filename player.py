

from cards import Card

class Player:
    def __init__(self, name: str, money: int) -> None:
        self.name = name
        self.money: int = money
        self.hole_cards: list[Card] = []

    def turn(self) -> str:
        print(f"Hole cards: ")
        self.print_hole_cards()
        print("\n")
        choice: str = input(f"What do you want to do (call, raise, fold)? you have {self.money} dollars: ")

        if choice == "call" or choice == "raise" or choice == "fold":
            return choice
        else:
            raise ValueError("invalid choice")

    def print_hole_cards(self):
        for card in self.hole_cards:
            print(card)

    def call(self):
        pass
