
from cards import Card
from constants import *







def find_strongest_hand(sorted_cards: list[Card], ace_low=False) -> tuple[list, str, int, Card]:
    hand = []
    type_of_hand = ""
    highest_card = None
    strength_of_hand: int = 0

    tmp = straight_flush(sorted_cards, ace_low)
    if tmp != None:
        hand = tmp
        type_of_hand = "straight flush"
        highest_card = find_highest_card(tmp, ace_low)
        strength_of_hand = 9
        return (hand, type_of_hand, strength_of_hand, highest_card)

    tmp = pair_s(sorted_cards)

    if tmp != None and len(tmp) == 4 and tmp[0].rank == tmp[-1].rank:
        hand = tmp
        type_of_hand = "four of a kind"
        highest_card = find_highest_card(tmp)
        strength_of_hand = 8
        return (hand, type_of_hand, strength_of_hand, highest_card)

    if tmp != None and len(tmp) == 5:
        hand = tmp
        type_of_hand = "full house"
        highest_card = find_highest_card(tmp)
        strength_of_hand = 7
        return (hand, type_of_hand, strength_of_hand, highest_card)


    tmp =  flush(sorted_cards)
    if tmp != None:
        hand = tmp
        type_of_hand = "flush"
        highest_card =  find_highest_card(tmp)
        strength_of_hand = 6
        return (hand, type_of_hand, strength_of_hand, highest_card)

    tmp =  straight(sorted_cards, ace_low)
    if tmp != None:
        hand = tmp
        type_of_hand = "straight"
        highest_card =  find_highest_card(tmp)
        strength_of_hand = 5
        return (hand, type_of_hand, strength_of_hand, highest_card)

    tmp =  pair_s(sorted_cards)
    if tmp != None and len(tmp) == 3:
        hand = tmp
        type_of_hand = "three of a kind"
        highest_card =  find_highest_card(tmp)
        strength_of_hand = 4
        return (hand, type_of_hand, strength_of_hand, highest_card)
    elif tmp != None and len(tmp) == 4:
        hand = tmp
        type_of_hand = "two pair"
        highest_card =  find_highest_card(tmp)
        strength_of_hand = 3
        return (hand, type_of_hand, strength_of_hand, highest_card)
    elif tmp != None and len(tmp) == 2:
        hand = tmp
        type_of_hand = "pair"
        highest_card =  find_highest_card(tmp)
        strength_of_hand = 2
        return (hand, type_of_hand, strength_of_hand, highest_card)


    hand = [ find_highest_card(sorted_cards)]
    type_of_hand = "high card"
    highest_card =  find_highest_card(sorted_cards)
    strength_of_hand = 1
    return (hand, type_of_hand, strength_of_hand, highest_card)





def find_highest_card(cards: list[Card], ace_low=False) -> Card:
    max = 0
    best_card: Card = Card(None, None)
    for card in cards:
        if card.get_rank(ace_low) > max:
            max = card.get_rank(ace_low)
            best_card = card

    return best_card

def sort_cards(total_cards: list[Card], ace_low=False):
    sorted_cards: list[Card] = []

    for i in range(len(total_cards)): #stored cards will always be length 7
        for card in total_cards:
            if card ==  find_highest_card(total_cards, ace_low):
                sorted_cards.append(card)
                total_cards.remove(card)

    return sorted_cards

def remove_duplicate_cards(sorted_cards: list[Card], rank_or_suit: str):
    removed_dup_cards: list[Card] = []
    if rank_or_suit == "rank":
        for card in sorted_cards:
            dup = False

            for c in removed_dup_cards:
                if c.rank == card.rank:
                    dup = True

            if dup:
                continue
            else:
                removed_dup_cards.append(card)


    elif rank_or_suit == "suit":
        for card in sorted_cards:
            dup = False
            for c in removed_dup_cards:
                if c.suit == card.suit:
                    dup = True
            if dup:
                continue
            else:
                removed_dup_cards.append(card)
    else:
        raise ValueError("invalid argument")

    return removed_dup_cards

def flush(sorted_cards: list[Card]) -> list[Card] | None:
    for suit in SUITS:
        flush: list[Card] = []
        for card in sorted_cards:
            if card.suit == suit:
                flush.append(card)

        if len(flush) >= 5:
            return flush[:5]

def straight(sorted_cards: list[Card], ace_low=False) -> list[Card] | None:
    straight: list[Card] = []
    check_cards = remove_duplicate_cards(sorted_cards, "rank")

    if len(check_cards) < 5:
        return None

    #the minus 4 is there because we are checking 5 cards at a time starting on the index of the for loop
    for i in range(len(check_cards) - 4):
        is_straight: bool = True
        for j in range(i, i+5):
            straight.append(check_cards[j])

        for i in range(4):
            if straight[i+1].get_rank(ace_low) != (straight[i].get_rank(ace_low) - 1):
                is_straight = False
                break

        if is_straight:
            return straight
        else:
            straight = []

    return None

def straight_flush(sorted_cards, ace_low=False) -> list[Card] | None:
    s = straight(sorted_cards, ace_low)

    if s != None:
        return flush(s)

    return None

def pair_s(sorted_cards: list[Card]) -> list[Card] | None:
    winning_hand: list[Card] = []
    checking_cards = sorted_cards.copy()
    for rank in RANKS:
        tmp: list[Card] = []
        for card in checking_cards:
            if card.rank == rank:
                tmp.append(card)

        #if 4 of a kind
        if len(tmp) == 4:
            winning_hand = tmp
            return winning_hand

        elif len(tmp) == 3:
            #makes sure 3 of a kind is always to the left of the list, eaiser for checking
            winning_hand = tmp + winning_hand

        elif len(tmp) == 2:
            winning_hand += tmp

        for c in tmp:
            if c in checking_cards:
                checking_cards.remove(c)

    if len(winning_hand) > 1:
        if len(winning_hand) == 6:
            winning_hand = sort_cards(winning_hand)
            winning_hand = winning_hand[:4]
        elif len(winning_hand) == 7:
            three_of_a_kind = winning_hand[:3]
            hand = sort_cards(winning_hand[3:])[:2]
            winning_hand = three_of_a_kind + hand

        return winning_hand
    else:
        return None
