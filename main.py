from playing_board import Playing_Board
from cards import Card
from player import Player

deck = Card(None, None)
deck = deck.create_deck()

game = Playing_Board(0, deck)
player = Player(100)




def main():
    game.deal_hole_cards(player)
    game.playing_interface()
    for i in range(0, 3):
        valid_choice = False

        while not valid_choice:
            try:
                player.Player_turn()
                valid_choice = True
            except ValueError as e:
                valid_choice = False
                print(e)

        if i == 0:
            game.flop()
        elif i == 1:
            game.turn()
        elif i == 2:
            game.river()



main()
