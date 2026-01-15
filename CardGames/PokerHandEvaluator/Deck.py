# card (suit, value -> display)
# deck (cards -> draw_pile, discard_pile, draw, discard, shuffle)
import random

# creating a deck
Suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
Ranks = ["A", "K", "Q", "J"]
nums = [str(i) for i in range(10, 1, -1)]
Ranks.extend(nums)

# assigning all ranks a nominal value
RANK_VALUES = {}
start_rank = 14
for rank in Ranks:
    RANK_VALUES[rank] = start_rank
    start_rank -= 1


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.value = RANK_VALUES[rank]

    def display_rank_and_suit(self):
        return f"This is the {self.rank} of {self.suit}"


# define Deck, shuffle mechanics
class Deck:
    def __init__(self):
        self.draw_pile = [Card(rank, suit)
            for suit in Suits
            for rank in Ranks
        ]
        self.discard_pile = []

    def draw(self):
        if not self.draw_pile:
            self.re_shuffle()
        card = self.draw_pile.pop()
        return card

    def deal_hand(self, number_of_cards):
        hand = []
        for _ in range(number_of_cards):
            card = self.draw()
            hand.append(card)
        return hand

    def discard(self, card):
        self.discard_pile.append(card)

    def shuffle(self):
        shuffle_mechanic(self.draw_pile)

    def re_shuffle(self):
        self.draw_pile = self.discard_pile[:]
        self.discard_pile = []
        shuffle_mechanic(self.draw_pile)


def shuffle_mechanic(cards):
    for i in range(len(cards) - 1, 0, -1):
        j = random.randint(0, i)
        cards[i], cards[j] = cards[j], cards[i]

deck_of_cards = Deck()

# for card in deck_of_cards.draw_pile:
#     print(card.value, card.suit)
