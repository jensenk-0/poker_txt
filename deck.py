from constants import *
from cards import Card
import random

class Deck:
    def __init__(self) -> None:
        self.deck = []

    def create_deck(self):
        #this will also shuffle deck

        for suit in SUITS:
            for rank in RANKS:
                self.deck.append(Card(rank, suit))

        random.shuffle(self.deck)

        return self.deck
