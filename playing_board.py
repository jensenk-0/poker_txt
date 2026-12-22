from typing_extensions import List
from cards import Card
from player import Player



class Playing_Board:
    def __init__(self, pot: int, deck: List[Card]) -> None:
        self.board: List[Card] = []
        self.pot: int = pot
        self.deck: List[Card] = deck

    def playing_interface(self) -> None:
        print("___________________________")
        print("___________________________")
        print(f"Board: {self.print_board()}")
        print("\n")
        print(f"Pot: {self.pot}")
        print("___________________________")
        print("___________________________")

    def print_board(self) -> str:
        board_str = ""
        for card in self.board:
            if card == self.board[-1]:
                board_str += f"{card.rank} of {card.suit}"
            else:
                board_str += f"{card.rank} of {card.suit} | "

        return board_str


    def flop(self) -> None:
        self.deck.pop(0) # burns the top card
        self.board = [self.deck.pop(0), self.deck.pop(1), self.deck.pop(2)]

        print("\n")
        print("Flop")
        self.playing_interface()

    def turn(self):
        self.deck.pop(0) # burns the top card
        self.board += [self.deck.pop(0)]

        print("\n")
        print("Turn")

        self.playing_interface()

    def river(self):
        self.deck.pop(0) # burns the top card
        self.board += [self.deck.pop(0)]

        print("\n")
        print("River")

        self.playing_interface()

    def showdown(self, player: Player):
        pass

    def deal_hole_cards(self, player: Player):
        player.hole_cards = [self.deck.pop(0), self.deck.pop(1)]
