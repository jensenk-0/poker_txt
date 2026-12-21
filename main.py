from playing_board import Playing_Board
from cards import Card
from player import Player

deck = Card(None, None)
deck = deck.create_deck()

game = Playing_Board(0, deck)
player = Player(100)
valid = False

game.playing_interface()

while not valid:
    try:
        player.Player_turn()
        valid = True
    except ValueError as e:
        valid = False
        print(e)
