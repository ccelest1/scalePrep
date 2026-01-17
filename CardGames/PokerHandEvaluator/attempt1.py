import random  # for shuffling

# straight = 5 or more cards in suit
# flush = 5 sequential cards
suits = ["Spades", "Diamonds", "Hearts", "Clubs"]
ranks = ["A", "K", "Q", "J"]
ranks.extend([str(i) for i in range(10, 1, -1)])
ranking_dict = {rank: 14 - i for i, rank in enumerate(ranks)}


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = ranking_dict[rank] if self.suit else None

    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        self.draw_pile = [Card(suit, rank) for suit in suits for rank in ranks]
        self.discard_pile = []

    # methods -> shuffle, re_shuffle
    def shuffle(self):
        if self.draw_pile:
            random.shuffle(self.draw_pile)
        else:
            self.re_shuffle()

    def re_shuffle(self):
        # still cards in draw_pile
        if self.draw_pile:
            self.discard_pile.extend(self.draw_pile)
            self.draw_pile = []
        # if we have no more cards in the draw_pile
        if not self.draw_pile:
            self.draw_pile = self.discard_pile[:]
        self.discard_pile = []
        self.shuffle()


deck = Deck()
deck.shuffle()

hand_ranks = [
    "Royal Flush",  # straight, flush, a -> 10, is_s, is_f, values[0] == 10
    "Straight Flush",  # straight, flush (same suit, 5 sequential) is_straight, is_flush
    "Four of a Kind",  # 4 of same suit (check 4 in suit_dict.values)
    "Full House",  # 3 of same suit, 2 of another suit -> values_sorted = [3,2]
    "Flush",  # 5 cards of same suit -> is_flush
    "Straight",  # 5 cards in sequential order -> is_straight
    "Three of a Kind",  # 3 of the same rank (if 3 in rank_counts)
    "Two Pair",  # 2 pairs of 2 cards of the same rank (if rank_counts = [2,2,1])
    "One Pair",  # 1 pair of 2 cards of same rank (if 2 in rank_counts)
    "High Card",  # none of above just greatest in values (max(Person.values()))- base case
]
hand_dict = {10 - i: rank for i, rank in enumerate(hand_ranks)}


# creating a person class, person will hold hand
class Person:
    def __init__(self):
        self.hand = []
        self.ranking = 0
        self.hand_ranking = ""
        self.values = []

    # player able to draw from deck, num = number of cards
    def draw(self, num):
        if deck.draw_pile and num <= 5 and len(deck.draw_pile) >= num:
            for _ in range(num):
                if not deck.draw_pile:
                    return
                card = deck.draw_pile.pop(0)
                self.hand.append(card)
                self.values.append(card.value)
            return self.hand
        else:
            deck.re_shuffle()
            self.draw(num)

    # player able to discard from deck
    def discard(self, num):
        if num > len(self.hand):
            return
        for _ in range(num):
            deck.discard_pile.append(self.hand.pop())
        return self.hand


Person1 = Person()
Person1.draw(5)
for card in Person1.hand:
    print(card.rank, card.suit)
print(Person1.values)


# evaluate hand
# we need to take the hand and ascertain the hand_ranking and priority for their current hand
def eval_hand(Person):


    suit_dict = {}
    rank_dict = {}
    for card in Person.hand:
        suit_dict[card.suit] = suit_dict.get(card.suit, 0) + 1
        rank_dict[card.rank] = rank_dict.get(card.rank, 0) + 1
    values_sorted = sorted(Person.values)
    # flush -> 5 cards in one suit
    is_flush = 5 in suit_dict.values()
    # straight -> 5 sequential
    is_straight = values_sorted == (list(range(values_sorted[0], values_sorted[0] + 5)))
    # for other checks
    rank_count = sorted(rank_dict.values(), reverse=True)
    royal = is_straight and is_flush and values_sorted[0] == 10
    # top - royal flush (straight, flush, starting from ace) ->
    if royal:
        eval_ranking = 10
    # straight flush
    elif is_straight and is_flush:
        eval_ranking = 9
    # four of a kind
    elif 4 in rank_count:
        eval_ranking = 8
    # full house
    elif rank_count == [3, 2]:
        eval_ranking = 7
    # flush
    elif is_flush:
        eval_ranking = 6
    # straight
    elif is_straight:
        eval_ranking = 5
    # three of a kind
    elif 3 in rank_count:
        eval_ranking = 4
    # two pair
    elif rank_count == [2, 2, 1]:
        eval_ranking = 3
    # one pair
    elif 2 in rank_count:
        eval_ranking = 2
    else:
        # base case - at the lowest its always going to be the highest card in the deck
        eval_ranking = 1

    Person.ranking = eval_ranking
    Person.hand_ranking = hand_dict[Person.ranking]


eval_hand(Person1)
print(Person1.ranking, Person1.hand_ranking)
