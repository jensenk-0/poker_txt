
from os import name

from playing_board import Playing_Board
from cards import Card
from player import Player
from deck import Deck
from check_hand import *
from bots import Bot








def round(game: Playing_Board, players: list[Player], high_player_index, low_player_index, high, low):
    game.intiial_bets(players[high_player_index], players[low_player_index], high, low)
    game.deal_hole_cards()
    game.start_round()
    game.flop()
    game.turn()
    game.river()

    print(game.showdown())


def main():
    deck = Deck()
    deck.create_deck()
    player = Player("player", 100)
    bot1, bot2, bot3, bot4 = Bot("bot1", 100), Bot("bot2", 100), Bot("bot3", 100), Bot("bot4", 100)
    players_in_game = [player, bot1, bot2]


    print("Welcome to Poker Night at the Terminal!")
    print(f"there are currently {len(players_in_game)} players")
    print("\n")

    while len(players_in_game) > 1:
        deck.create_deck()
        game = Playing_Board(deck.deck, players_in_game)
        for player in players_in_game:
            if player.money <= 0:
                players_in_game.remove(player)

        low = 0
        high = 1

        round(game, players_in_game, 0, 0, 20, 10)
        print("\n")


        if low >= len(players_in_game) - 1:
            low = 0
        else:
            low += 1

        if high >= len(players_in_game) - 1:
            high = 0
        else:
            high += 1


    print(f"{players_in_game[0].name} has won the tornament!")

main()
