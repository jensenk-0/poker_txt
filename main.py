
from functools import total_ordering

from playing_board import Playing_Board
from cards import Card
from player import Player
from deck import Deck
from check_hand import *
deck = Deck()
deck.create_deck()
player = Player("player", 100)
players = [player]

game = Playing_Board(deck.deck, players)


def player_turns(players_in_game: list[Player]):
    for player in players_in_game:
        valid_choice = False
        while not valid_choice:
            try:
                turn = player.turn()
                game.handle_player_action(player, turn[0], turn[1])
                valid_choice = True
            except ValueError as e:
                valid_choice = False
                print(e)
                print("\n")
                game.playing_interface()




def round(game: Playing_Board, players: list[Player], high_player_index, low_player_index, high, low):
    game.deal_hole_cards()
    game.start_round(players[high_player_index], players[low_player_index], high, low)
    player_turns(players)
    game.flop()
    player_turns(players)
    game.turn()
    player_turns(players)
    game.river()
    player_turns(players)
    print(game.showdown())





def main():
    round(game, players, 0, 0, 20, 10)
main()
