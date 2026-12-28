from check_hand import find_strongest_hand, sort_cards
from cards import Card
from player import Player
from constants import *



class Playing_Board:
    def __init__(self, deck: list[Card]) -> None:
        self.board: list[Card] = []
        self.pot: int = 0
        self.deck: list[Card] = deck
        self.high_bind = 0
        self.low_bind = 0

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


    def showdown(self, players_in_game: list[Player], ace_low=False):
        winner: str = ""

        winning_hand: list[Card] = []
        winning_hand_strength: int = 0
        winning_hand_type: str = ""
        winning_hand_highest_card: Card = Card("0", "None")

        for player in players_in_game:
            total_cards = player.hole_cards + self.board
            player_hand = sort_cards(total_cards, ace_low)
            hand, type_of_hand, strength_of_hand, highest_card = find_strongest_hand(player_hand, ace_low)

            if strength_of_hand > winning_hand_strength:
                winner = player.name
                winning_hand = hand
                winning_hand_strength = strength_of_hand
                winning_hand_type = type_of_hand
                winning_hand_highest_card = highest_card

            elif strength_of_hand == winning_hand_strength:
                check_high_card = True
                winner_tmp = winning_hand.copy()
                challenger_tmp = hand.copy()

                while check_high_card:
                    if highest_card.get_rank(ace_low) > winning_hand_highest_card.get_rank(ace_low):

                        hand = challenger_tmp
                        winning_hand = winner_tmp

                        winner = player.name
                        winning_hand = hand
                        winning_hand_strength = strength_of_hand
                        winning_hand_type = type_of_hand
                        winning_hand_highest_card = highest_card
                        check_high_card = False

                    elif highest_card.get_rank(ace_low) == winning_hand_highest_card.get_rank(ace_low):
                        hand.remove(highest_card)
                        winning_hand.remove(winning_hand_highest_card)
                    else:
                        hand = challenger_tmp
                        winning_hand = winner_tmp
                        check_high_card = False

        for card in winning_hand:
            print(card)
        return f"{winner} wins with {winning_hand_type}!"


    def deal_hole_cards(self, players: list[Player]) -> None:
        for player in players:
            player.hole_cards = [self.deck.pop(0), self.deck.pop(1)]
