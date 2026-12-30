from check_hand import find_strongest_hand, sort_cards
from cards import Card
from player import Player
from constants import *
from bots import Bot



class Playing_Board:
    def __init__(self, deck: list[Card], players: list[Player]) -> None:
        self.deck: list[Card] = deck
        self.players = players
        self.board: list[Card] = []
        self.pot: int = 0
        self.high_bind = 0
        self.low_bind = 0
        self.highest_bet = 0

    def playing_interface(self) -> None:
        print("___________________________")
        print("___________________________")
        print(f"Board: {self.print_board()}")
        print("\n")
        print(f"highest bet: {self.highest_bet}")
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

    def intiial_bets(self, player_high, player_low, high, low):


        self.high_bind = high
        self.low_bind = low

        if player_high.money < self.high_bind:
            self.pot += player_high.money
            player_high.money = 0
        else:
            self.pot += high
            player_high.money -= high

        if player_low.money < self.low_bind:
            self.pot += player_low.money
            player_low.money = 0
        else:
            self.pot += low
            player_low.money -= low

        print(f"{player_high.name} has placed high blind of {high}")
        print(f"{player_low.name} has placed low blind of {low}")

    def start_round(self):
        self.board = []
        print("players: ")
        for player in self.players:
            print(f"{player.name} ")

        self.player_turns(self.players)

    def player_turns(self, players_in_game: list[Player]):
        for player in players_in_game:
            valid_choice = False
            while not valid_choice:
                try:
                    self.playing_interface()
                    turn = player.turn()
                    self.handle_player_action(player, turn[0], turn[1])
                    valid_choice = True
                except ValueError as e:
                    valid_choice = False
                    print(e)
                    print("\n")


    def handle_player_action(self, player: Player | Bot, player_choice: str, raise_bet: int=0):
        if player_choice == "call":

            if player.money < self.highest_bet:
                self.pot += player.money
                player.money = 0
            else:
                player.money -= self.highest_bet
                self.pot += self.highest_bet

        elif player_choice == "raise" and player.money >= raise_bet:
            player.money -= raise_bet
            self.highest_bet = raise_bet
            self.pot += self.highest_bet

        elif player_choice == "fold":
            self.players.remove(player)

        else:
            raise ValueError("invalid choice")

        print(f"{player.name} choice was {player_choice}")


    def flop(self) -> None:
        self.highest_bet = 0
        self.deck.pop(0) # burns the top card
        self.board = [self.deck.pop(0), self.deck.pop(1), self.deck.pop(2)]

        print("\n")
        print("Flop")
        self.player_turns(self.players)

    def turn(self):
        self.highest_bet = 0
        self.deck.pop(0) # burns the top card
        self.board += [self.deck.pop(0)]

        print("\n")
        print("Turn")

        self.player_turns(self.players)

    def river(self):
        self.highest_bet = 0
        self.deck.pop(0) # burns the top card
        self.board += [self.deck.pop(0)]

        print("\n")
        print("River")

        self.player_turns(self.players)


    def showdown(self, ace_low=False):
        winner: str = ""
        winning_hand: list[Card] = []
        winning_hand_strength: int = 0
        winning_hand_type: str = ""
        winning_hand_highest_card: Card = Card("0", "None")

        for player in self.players:
            total_cards = player.hole_cards + self.board
            player_hand = sort_cards(total_cards, ace_low)
            hand, type_of_hand, strength_of_hand, highest_card = find_strongest_hand(player_hand, ace_low)

            if strength_of_hand > winning_hand_strength or (strength_of_hand == winning_hand_strength and highest_card.get_rank() > winning_hand_highest_card.get_rank()):
                winner = player.name
                winning_hand = hand
                winning_hand_strength = strength_of_hand
                winning_hand_type = type_of_hand
                winning_hand_highest_card = highest_card



        for card in winning_hand:
            print(card)
        return f"{winner} wins with {winning_hand_type}!"


    def deal_hole_cards(self) -> None:
        for player in self.players:
            player.hole_cards = [self.deck.pop(0), self.deck.pop(1)]
