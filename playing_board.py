from typing_extensions import List
from cards import Card


class Playing_Board:
    def __init__(self, pot: int, deck: List[Card]) -> None:
        self.board: List[Card] = []
        self.pot: int = pot
        self.deck: List[Card] = deck

    def playing_interface(self) -> None:
        print("___________________________")
        print("        Poker Night        ")
        print("___________________________")
        print("\n")
        print(f"Board: {self.print_board()}")
        print("\n")
        print(f"Pot: {self.pot}")
        print("\n")
        print("___________________________")
        print("___________________________")

    def print_board(self) -> None:
        for card in self.board:
            print(f"{card} ")
