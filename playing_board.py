
from ast import Store
from audioop import reverse

from cards import Card
from player import Player
from constants import *



class Playing_Board:
    def __init__(self, deck: list[Card]) -> None:
        self.board: list[Card] = []
        self.pot: int = 0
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

    def showdown(self, players_in_game: list[Player]):
        winning_hand = []
        highest_card = Card(None, None)

        for player in players_in_game:
            cards = self.sort_cards(player.hole_cards)

            winning_hand = self.straight(cards)
            highest_card = self.find_highest_card(cards)

            if winning_hand == None and highest_card.rank == "Ace":
                cards = self.sort_cards(player.hole_cards, ace_low=True)
                winning_hand = self.straight(cards)
                highest_card = self.find_highest_card(cards, ace_low=True)

        return highest_card



    def deal_hole_cards(self, players: list[Player]):
        for player in players:
            player.hole_cards = [self.deck.pop(0), self.deck.pop(1)]

    def find_highest_card(self, cards: list[Card], ace_low=False) -> Card:
        max = 0
        best_card: Card = Card(None, None)
        for card in cards:
            if card.get_rank(ace_low) > max:
                max = card.get_rank(ace_low)
                best_card = card

        return best_card

    def sort_cards(self, hole_cards: list[Card], ace_low=False):
        total_cards = hole_cards + self.board
        sorted_cards = []

        for i in range(7): #stored cards will always be length 7
            for card in total_cards:
                if card == self.find_highest_card(total_cards, ace_low):
                    sorted_cards.append(card)
                    total_cards.remove(card)

        return sorted_cards

    def flush(self, sorted_cards: list[Card]) -> list[Card] | None:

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

    def straight(self, sorted_cards: list[Card], ace_low=False) -> list[Card] | None:
        straight: list[Card] = []

        #the minus 4 is there because we are checking 5 cards at a time starting on the index of the for loop
        for i in range(len(sorted_cards) - 4):
            is_straight: bool = True
            for j in range(i, i+5):
                straight.append(sorted_cards[j])

            for i in range(4):
                if straight[i+1].get_rank(ace_low) != (straight[i].get_rank(ace_low) - 1):
                    is_straight = False
                    break

            if is_straight:
                return straight
            else:
                straight = []

        return None
