from inspect import CO_VARKEYWORDS

from playing_board import Playing_Board
from cards import Card
from player import Player
from deck import Deck

deck = Deck()
deck.create_deck()

game = Playing_Board(deck.deck)
player = Player("player", 100)
players = [player]

def main():
    game.start_round()
    game.deal_hole_cards(players)
    game.flop()
    game.turn()
    game.river()
    game.board = [Card("4", "Spades"), Card("5", "Hearts"), Card("2", "Clubs"), Card("8", "Diamonds"), Card("Jack", "Hearts")]
    player.hole_cards = [Card("3", "Spades"), Card("9", "Spades")]
    game.playing_interface()
    player.turn()
    print(game.showdown(players))













main()
