from constants import SUITS, RANKS

class Card:
    def __init__(self, rank, suit) -> None:
        self.rank: str = rank #convert rank to int if 2-10 including
        self.suit: str = suit

    def create_deck(self):
        deck_of_cards = []
        for suit in SUITS:
            for rank in RANKS:
                deck_of_cards.append(Card(rank, suit))

        return deck_of_cards

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"
