import random

from constants import *

class Card:
    def __init__(self, rank, suit) -> None:
        self.rank: str = rank #convert rank to int if 2-10 including
        self.suit: str = suit


    def get_rank(self, ace_low=False):
        if self.rank == "Ace":
            if ace_low:
                return ACE_VALUE_LOW
            else:
                return ACE_VALUE_HIGH
        elif self.rank == "King":
            return KING_VALUE
        elif self.rank == "Queen":
            return QUEEN_VALUE
        elif self.rank == "Jack":
            return JACK_VALUE
        else:
            return int(self.rank)



    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"
