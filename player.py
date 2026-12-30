
from cards import Card

class Player:
    def __init__(self, name: str, money: int) -> None:
        self.name = name
        self.money: int = money
        self.hole_cards: list[Card] = []

    def turn(self) -> tuple[str, int]:
        print(f"It is {self.name}'s turn")
        print("\n")
        print(f"Hole cards: ")
        self.print_hole_cards()
        print("\n")
        choice: str = input(f"What do you want to do (call, raise, fold)? you have {self.money} dollars: ")

        if choice == "call" or choice == "raise" or choice == "fold":
            if choice == "raise":
                amount = input("How much money do you want to bet (has to be higher than the call amount): ")
                if self.money >= int(amount):
                    return (choice, int(amount))
                else:
                    raise ValueError("invalid input")
            else:
                return (choice, 0)

        else:
            raise ValueError("invalid choice")

    def print_hole_cards(self):
        for card in self.hole_cards:
            print(card)
