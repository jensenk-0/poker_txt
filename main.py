from playing_board import Playing_Board
from cards import Card
from player import Player
from deck import Deck

deck = Deck()
deck.create_deck()

game = Playing_Board(deck.deck)
player = Player(100)
players = [player]

def main():
    game.start_round()
    game.deal_hole_cards(players)
    game.flop()
    game.turn()
    game.river()
    game.board= [Card("4", "Hearts"), Card("5", "Spades"), Card("Ace", "Hearts"), Card("8", "Spades"), Card("Jack", "Hearts")]
    player.hole_cards = [Card("3", "Diamonds"), Card("2", "Hearts")]
    game.playing_interface()
    player.turn()
    cards = game.sort_cards(player.hole_cards,ace_low=True)
    hand = game.straight(cards, ace_low=True)

    for c in cards:
        print(c)

    print("\n")

    if hand != None:
        for c in hand:
            print(c)








main()
