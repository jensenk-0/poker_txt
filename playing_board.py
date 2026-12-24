
from ast import Store
from audioop import reverse

from cards import Card
from player import Player
from constants import *



class Playing_Board:
    def __init__(self, pot: int, deck: list[Card]) -> None:
        self.board: list[Card] = []
        self.pot: int = pot
        self.deck: list[Card] = deck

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
                board_str += f"{card}"
            else:
                board_str += f"{card} | "

        return board_str

    def start_round(self):
        print("\n")
        print("starting round")
        self.playing_interface()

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

    def showdown(self):
        pass

    def deal_hole_cards(self, players: list[Player]):
        for player in players:
            player.hole_cards = [self.deck.pop(0), self.deck.pop(1)]

    def find_highest_card(self, cards: list[Card]):
        max = 0
        best_card = None
        for card in cards:
            if card.get_rank() > max:
                max = card.get_rank()
                best_card = card

        return best_card

    def sort_cards(self, hole_cards: list[Card]):
        total_cards = hole_cards + self.board
        sorted_cards = []

        for i in range(7): #stored cards will always be length 7
            for card in total_cards:
                if card == self.find_highest_card(total_cards):
                    sorted_cards.append(card)
                    total_cards.remove(card)

        return sorted_cards

    def flush(self, sorted_cards: list[Card]):

        checking_cards = sorted_cards.copy()
        flush: list[Card] = []

        for card in sorted_cards:
            flush.append(card)
            checking_cards.remove(card)
            for check_card in checking_cards:
                if card.suit == check_card.suit:
                    flush.append(check_card)

                if len(flush) == 5:
                    return flush

        return None
