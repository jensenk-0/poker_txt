
from ast import Store
from audioop import reverse
from socket import timeout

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

    def showdown(self, players_in_game: list[Player], ace_low=False):
        winner: str = ""

        winning_hand: list[Card] = []
        winning_hand_strength: int = 0
        winning_hand_type: str = ""
        winning_hand_highest_card: Card = Card("0", "None")

        for player in players_in_game:
            total_cards = player.hole_cards + self.board
            player_hand = self.sort_cards(total_cards, ace_low)
            hand, type_of_hand, strength_of_hand, highest_card = self.find_strongest_hand(player_hand, ace_low)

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









    def find_strongest_hand(self, sorted_cards: list[Card], ace_low=False) -> tuple[list, str, int, Card]:
        hand = []
        type_of_hand = ""
        highest_card = None
        strength_of_hand: int = 0

        tmp = self.straight_flush(sorted_cards, ace_low)
        if tmp != None:
            hand = tmp
            type_of_hand = "straight flush"
            highest_card = self.find_highest_card(tmp, ace_low)
            strength_of_hand = 9
            return (hand, type_of_hand, strength_of_hand, highest_card)

        tmp = self.pair_s(sorted_cards)

        if tmp != None and len(tmp) == 4 and tmp[0].rank == tmp[-1].rank:
            hand = tmp
            type_of_hand = "four of a kind"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 8
            return (hand, type_of_hand, strength_of_hand, highest_card)

        if tmp != None and len(tmp) == 5:
            hand = tmp
            type_of_hand = "full house"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 7
            return (hand, type_of_hand, strength_of_hand, highest_card)


        tmp = self.flush(sorted_cards)
        if tmp != None:
            hand = tmp
            type_of_hand = "flush"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 6
            return (hand, type_of_hand, strength_of_hand, highest_card)

        tmp = self.straight(sorted_cards, ace_low)
        if tmp != None:
            hand = tmp
            type_of_hand = "straight"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 5
            return (hand, type_of_hand, strength_of_hand, highest_card)

        tmp = self.pair_s(sorted_cards)
        if tmp != None and len(tmp) == 3:
            hand = tmp
            type_of_hand = "three of a kind"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 4
            return (hand, type_of_hand, strength_of_hand, highest_card)
        elif tmp != None and len(tmp) == 4:
            hand = tmp
            type_of_hand = "two pair"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 3
            return (hand, type_of_hand, strength_of_hand, highest_card)
        elif tmp != None and len(tmp) == 2:
            hand = tmp
            type_of_hand = "pair"
            highest_card = self.find_highest_card(tmp)
            strength_of_hand = 2
            return (hand, type_of_hand, strength_of_hand, highest_card)


        hand = [self.find_highest_card(sorted_cards)]
        type_of_hand = "high card"
        highest_card = self.find_highest_card(sorted_cards)
        strength_of_hand = 1
        return (hand, type_of_hand, strength_of_hand, highest_card)










    def deal_hole_cards(self, players: list[Player]) -> None:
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

    def sort_cards(self, total_cards: list[Card], ace_low=False):
        sorted_cards: list[Card] = []

        for i in range(len(total_cards)): #stored cards will always be length 7
            for card in total_cards:
                if card == self.find_highest_card(total_cards, ace_low):
                    sorted_cards.append(card)
                    total_cards.remove(card)

        return sorted_cards

    def flush(self, sorted_cards: list[Card]) -> list[Card] | None:
        for suit in SUITS:
            flush: list[Card] = []
            for card in sorted_cards:
                if card.suit == suit:
                    flush.append(card)

            if len(flush) >= 5:
                return flush[:5]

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

    def straight_flush(self, sorted_cards, ace_low=False) -> list[Card] | None:
        straight = self.straight((sorted_cards), ace_low)

        if straight != None:
            return self.flush(straight)

        return None

    def pair_s(self, sorted_cards: list[Card]) -> list[Card] | None:
        winning_hand: list[Card] = []
        checking_cards = sorted_cards.copy()
        for rank in RANKS:
            tmp: list[Card] = []
            for card in checking_cards:
                if card.rank == rank:
                    tmp.append(card)

            #if 4 of a kind
            if len(tmp) == 4:
                winning_hand = tmp
                return winning_hand

            elif len(tmp) == 3:
                #makes sure 3 of a kind is always to the left of the list, eaiser for checking
                winning_hand = tmp + winning_hand

            elif len(tmp) == 2:
                winning_hand += tmp

            for c in tmp:
                if c in checking_cards:
                    checking_cards.remove(c)

        if len(winning_hand) > 1:
            if len(winning_hand) == 6:
                winning_hand = self.sort_cards(winning_hand)
                winning_hand = winning_hand[:4]
            elif len(winning_hand) == 7:
                three_of_a_kind = winning_hand[:3]
                for c in three_of_a_kind:
                    print(c)
                print("\n")
                hand = self.sort_cards(winning_hand[3:])[:2]
                for c in hand:
                    print(c)
                print("\n")

                winning_hand = three_of_a_kind + hand

            return winning_hand
        else:
            return None
