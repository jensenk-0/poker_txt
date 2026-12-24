from playing_board import Playing_Board
from cards import Card
from player import Player
from deck import Deck

deck = Deck()
deck.create_deck()

game = Playing_Board(0, deck.deck)
player = Player(100)
players = [player]

def main():
    game.start_round()
    game.deal_hole_cards(players)
    game.flop()
    game.turn()
    game.river()
    game.board= [Card("King", "Hearts"), Card("2", "Hearts"), Card("Ace", "Hearts"), Card("8", "Spades"), Card("4", "Hearts")]
    player.hole_cards = [Card("Queen", "Hearts"), Card("3", "Hearts")]
    player.turn()

    cards = game.sort_cards(player.hole_cards)

    for card in cards:
        print(card)

    print("\n")
    f = game.flush(cards)

    if f != None:
        for c in f:
            print(c)



main()
