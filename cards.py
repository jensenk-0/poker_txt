import random

from typing_extensions import List
from constants import SUITS, RANKS

class Card:
    def __init__(self, rank, suit) -> None:
        self.rank: str = rank #convert rank to int if 2-10 including
        self.suit: str = suit

    def create_deck(self):
        #this will also shuffle deck

        deck_of_cards: List[Card] = []
        for suit in SUITS:
            for rank in RANKS:
                deck_of_cards.append(Card(rank, suit))

        random.shuffle(deck_of_cards)

        return deck_of_cards






    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"
