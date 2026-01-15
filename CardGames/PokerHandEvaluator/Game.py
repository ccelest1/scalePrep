from Deck import deck_of_cards

# 1. figure out method to generate a 52 card deck
# 2. shuffle deck
# 3. Deal 5 card hand (using draw on the Deck class)
# 4. Eval and return hand's ranking
# 5. Define a dict of hand rankings, and then an array where the larger index of two hands is the winner


def ranks_and_suits(hand):

    rank_dict = {}
    suit_dict = {}
    suit_dict_values = {}

    for card in hand:
        if card.rank not in rank_dict:
            rank_dict[card.rank] = []
        if isinstance(rank_dict[card.rank], list):
            rank_dict[card.rank].append(card.suit)

        if card.suit not in suit_dict:
            suit_dict[card.suit] = []
            suit_dict_values[card.suit] = []
        if isinstance(suit_dict[card.suit], list):
            suit_dict[card.suit].append(card.rank)
            suit_dict_values[card.suit].append(card.value)

    def determine_hand(ranks, suits):
        # base case of high card
        evaluation = max(suits.values())

        rank_counts = [len(ranks[rank]) for rank in ranks]

        # determining royal flush
        royal_flush = ["A", "K", "Q", "J", "10"]

        sorted_suit_values = sorted(card.value for card in hand)

        for suit in suit_dict:
            # above
            if set(royal_flush).issubset(suit_dict[suit]):
                evaluation = "Royal Flush"
                break
            # determine straight flush
            if len(suit_dict[suit]) == 5:
                sorted_nums = sorted(suit_dict_values[suit])
                if sorted_nums == list(
                    range(suit_dict[suit][0], suit_dict[suit][0] + 5)
                ):
                    evaluation = "Straight Flush"
                    break
                else:
                    evaluation = "Flush"

        # determine straight
        if sorted_suit_values == list(range(sorted_suit_values[0], sorted_suit_values[0] + 5)):
            evaluation = "Straight"

        # determine full house
        if 3 in rank_counts and 2 in rank_counts:
            evaluation = "Full House"

        for rank in rank_dict:
            values = rank_dict[rank]
            # determine four of a kind
            if len(values) == 4:
                evaluation = "Four of a Kind"
            if len(values) == 3:
                evaluation = "Three of a Kind"

        # determine two pair
        occurrences = {}
        for rank in rank_counts:
            occurrences[rank] = occurrences.get(rank, 0) + 1
        if 2 in occurrences:
            if occurrences[2] == 2:
                evaluation = "Two Pair"
            if occurrences[2] == 1:
                evaluation = "One Pair"

        return evaluation

    return determine_hand(rank_dict, suit_dict)


"""
# determine straight
sorted_values = sorted([card.value for card in hand])
if sorted_values == list(range(sorted_values[0], sorted_values[0] + 5)):
    return "Straight"

# check four of a kind

# check full house

 # checking royal flush

        # checking straight flush


        # flush
        if len(suit_dict[card.suit]) == 5:
            return "Flush"
"""


deck_of_cards.shuffle()
hand = deck_of_cards.deal_hand(5)
for card in hand:
    print(card.suit, card.rank, card.value)
ranking = ranks_and_suits(hand)
print(ranking)
